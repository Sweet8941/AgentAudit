"""Legacy HTTP API. Prefer api_fastapi.py for new deployments.

This module provides a simpler HTTP API for backward compatibility.
For new deployments, use the FastAPI-based API instead (api-fastapi CLI command).
"""
from __future__ import annotations

import json
import shutil
import threading
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse

from agentaudit.agents.orchestrator import OrchestratorAgent
from agentaudit.agents.review import create_review_agent
from agentaudit.config import load_llm_config, load_role_llm_config
from agentaudit.progress import FileProgress
from agentaudit.repo_fetcher import resolve_repository_target
from agentaudit.report import write_audit_result
from agentaudit.scanners.external import _resolve_executable


@dataclass
class TaskState:
    task_id: str
    status: str
    created_at: str
    updated_at: str
    target: str
    output_dir: str
    scanner_names: list[str] | None = None
    mode: str = "standard"
    review: bool = True
    validate: bool = True
    use_llm: bool = False
    llm_profile: str | None = None
    llm_rounds: int = 1
    llm_top_n: int = 20
    runtime_execute: bool = False
    message: str = ""
    reports: dict[str, str] = field(default_factory=dict)
    summary: dict[str, Any] = field(default_factory=dict)


class TaskStore:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.tasks_dir = self.root / "tasks"
        self.tasks_dir.mkdir(exist_ok=True)
        self._lock = threading.Lock()
        self._tasks: dict[str, TaskState] = {}
        self._load_existing()

    def create(self, payload: dict[str, Any]) -> TaskState:
        task_id = uuid.uuid4().hex[:12]
        output_dir = self.tasks_dir / task_id / "report"
        now = _now()
        state = TaskState(
            task_id=task_id,
            status="queued",
            created_at=now,
            updated_at=now,
            target=str(payload.get("target") or "").strip(),
            output_dir=str(output_dir),
            scanner_names=_as_optional_string_list(payload.get("scanner_names") or payload.get("scanners")),
            mode=str(payload.get("mode") or "standard"),
            review=bool(payload.get("review", True)),
            validate=bool(payload.get("validate", True)),
            use_llm=bool(payload.get("llm", payload.get("use_llm", False))),
            llm_profile=_optional_text(payload.get("llm_profile")),
            llm_rounds=_as_int(payload.get("llm_rounds"), 1),
            llm_top_n=_as_int(payload.get("llm_top_n"), 20),
            runtime_execute=bool(payload.get("runtime_execute", False)),
        )
        if not state.target:
            raise ValueError("Request JSON must include non-empty target.")
        self.save(state)
        return state

    def get(self, task_id: str) -> TaskState | None:
        with self._lock:
            return self._tasks.get(task_id)

    def all(self) -> list[TaskState]:
        with self._lock:
            return sorted(self._tasks.values(), key=lambda item: item.created_at, reverse=True)

    def save(self, state: TaskState) -> None:
        state.updated_at = _now()
        task_dir = self.tasks_dir / state.task_id
        task_dir.mkdir(parents=True, exist_ok=True)
        with self._lock:
            self._tasks[state.task_id] = state
            (task_dir / "state.json").write_text(
                json.dumps(asdict(state), ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

    def events_path(self, task_id: str) -> Path:
        return self.tasks_dir / task_id / "events.jsonl"

    def _load_existing(self) -> None:
        for state_path in self.tasks_dir.glob("*/state.json"):
            try:
                data = json.loads(state_path.read_text(encoding="utf-8"))
                state = TaskState(**data)
            except Exception:
                continue
            self._tasks[state.task_id] = state


def serve_api(workdir: Path, host: str = "127.0.0.1", port: int = 8765) -> int:
    store = TaskStore(workdir)

    class Handler(AgentAuditAPIHandler):
        task_store = store

    server = ThreadingHTTPServer((host, port), Handler)
    print(f"AgentAudit backend API listening on http://{host}:{port}")
    print(f"Task state directory: {store.root}")
    server.serve_forever()
    return 0


class AgentAuditAPIHandler(BaseHTTPRequestHandler):
    task_store: TaskStore

    def do_OPTIONS(self) -> None:
        self._send_empty(HTTPStatus.NO_CONTENT)

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/api/health":
            self._send_json({"status": "ok", "time": _now()})
            return
        if path == "/api/tools/status":
            self._send_json(tool_status())
            return
        if path == "/api/tasks":
            self._send_json({"tasks": [asdict(task) for task in self.task_store.all()]})
            return

        parts = [unquote(part) for part in path.strip("/").split("/") if part]
        if len(parts) >= 3 and parts[:2] == ["api", "tasks"]:
            task_id = parts[2]
            state = self.task_store.get(task_id)
            if state is None:
                self._send_json({"error": "task not found"}, HTTPStatus.NOT_FOUND)
                return
            if len(parts) == 3:
                self._send_json(asdict(state))
                return
            if len(parts) == 4 and parts[3] == "events":
                self._send_text(_read_text(self.task_store.events_path(task_id)), "application/x-ndjson; charset=utf-8")
                return
            if len(parts) == 5 and parts[3] == "report":
                report_path = state.reports.get(parts[4])
                if not report_path:
                    self._send_json({"error": "report not available"}, HTTPStatus.NOT_FOUND)
                    return
                content_type = {
                    "html": "text/html; charset=utf-8",
                    "markdown": "text/markdown; charset=utf-8",
                    "json": "application/json; charset=utf-8",
                    "pdf": "application/pdf",
                    "sarif": "application/json; charset=utf-8",
                }.get(parts[4], "text/plain; charset=utf-8")
                if parts[4] == "pdf":
                    self._send_file(Path(report_path), content_type)
                    return
                self._send_text(_read_text(Path(report_path)), content_type)
                return

        self._send_json({"error": "not found"}, HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        if path != "/api/tasks":
            self._send_json({"error": "not found"}, HTTPStatus.NOT_FOUND)
            return
        try:
            payload = self._read_json()
            state = self.task_store.create(payload)
        except Exception as exc:
            self._send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            return

        thread = threading.Thread(target=_run_task, args=(self.task_store, state.task_id), daemon=True)
        thread.start()
        self._send_json(asdict(state), HTTPStatus.ACCEPTED)

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("Request body must be a JSON object.")
        return data

    def _send_empty(self, status: HTTPStatus) -> None:
        self.send_response(status)
        self._send_headers()
        self.end_headers()

    def _send_json(self, data: dict[str, Any], status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self._send_headers("application/json; charset=utf-8", len(body))
        self.end_headers()
        self.wfile.write(body)

    def _send_text(self, text: str, content_type: str, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = text.encode("utf-8")
        self.send_response(status)
        self._send_headers(content_type, len(body))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str, status: HTTPStatus = HTTPStatus.OK) -> None:
        try:
            body = path.read_bytes()
        except OSError:
            self._send_json({"error": "report file not readable"}, HTTPStatus.NOT_FOUND)
            return
        self.send_response(status)
        self._send_headers(content_type, len(body))
        self.end_headers()
        self.wfile.write(body)

    def _send_headers(self, content_type: str | None = None, content_length: int | None = None) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        if content_type:
            self.send_header("Content-Type", content_type)
        if content_length is not None:
            self.send_header("Content-Length", str(content_length))


def _run_task(store: TaskStore, task_id: str) -> None:
    state = store.get(task_id)
    if state is None:
        return
    events = FileProgress(store.events_path(task_id))
    state.status = "running"
    state.message = "Task started."
    store.save(state)
    events("backend-agent", "started", f"Task {task_id} started.")

    try:
        resolved = resolve_repository_target(state.target)
        output_dir = Path(state.output_dir)
        audit = OrchestratorAgent(
            review_agent=create_review_agent(state.use_llm, state.llm_profile, state.llm_rounds, state.llm_top_n),
            progress=events,
        ).audit(
            resolved.path,
            scanner_names=state.scanner_names,
            mode=state.mode,
            review=state.review,
            validate=state.validate,
            output_dir=output_dir,
            runtime_execute=state.runtime_execute,
            llm_available=state.use_llm,
        )
        reports = write_audit_result(audit, output_dir)
        state.status = "completed"
        state.message = f"Scan completed with {len(audit.findings)} finding(s)."
        state.reports = {
            "json": str(reports.json_path),
            "markdown": str(reports.markdown_path),
            "html": str(reports.html_path),
        }
        if reports.pdf_path:
            state.reports["pdf"] = str(reports.pdf_path)
        if reports.sarif_path:
            state.reports["sarif"] = str(reports.sarif_path)
        state.summary = {
            "findings": len(audit.findings),
            "reviews": len(audit.reviews),
            "validations": len(audit.validations),
            "scanner_runs": [result.to_status_dict() for result in audit.scanner_results],
        }
        events("backend-agent", "completed", state.message)
    except Exception as exc:
        state.status = "failed"
        state.message = str(exc)
        events("backend-agent", "failed", str(exc))
    finally:
        store.save(state)


def tool_status() -> dict[str, Any]:
    llm_profiles = {}
    for profile in ["xfyun", "siliconflow", "aihubmix", "default"]:
        config = load_llm_config(enabled=True, profile=profile)
        llm_profiles[profile] = {
            "provider": config.provider,
            "base_url": config.base_url,
            "model": config.model,
            "api_key": "configured" if config.api_key else "missing",
            "ready": config.is_ready,
        }
    llm_roles = {}
    for role in ["auditor", "critic", "judge"]:
        config = load_role_llm_config(role, enabled=True)
        llm_roles[role] = {
            "profile": config.profile,
            "provider": config.provider,
            "base_url": config.base_url,
            "model": config.model,
            "api_key": "configured" if config.api_key else "missing",
            "ready": config.is_ready,
        }

    tools = {}
    for name in ["semgrep", "bandit", "pip-audit", "gitleaks", "osv-scanner", "codeql", "joern-parse", "docker"]:
        path = _resolve_executable(name) if name != "docker" else _resolve_docker()
        tools[name] = {"available": bool(path), "path": path or ""}
    return {
        "generated_at": _now(),
        "tools": tools,
        "llm_profiles": llm_profiles,
        "llm_roles": llm_roles,
        "notes": [
            "CodeQL requires query packs or network pack download for database analyze.",
            "Joern is intentionally limited by AGENTAUDIT_JOERN_MAX_SOURCE_FILES for large real-world projects.",
        ],
    }


def _resolve_docker() -> str | None:
    found = shutil.which("docker")
    if found:
        return found
    candidates = [
        Path("C:/Users/yayag/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe"),
        Path("C:/Program Files/Docker/Docker/resources/bin/docker.exe"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    return None


def _as_optional_string_list(value: Any) -> list[str] | None:
    if value is None:
        return None
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [str(item) for item in value if str(item).strip()]
    return None


def _optional_text(value: Any) -> str | None:
    text = str(value or "").strip()
    return text or None


def _as_int(value: Any, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()
