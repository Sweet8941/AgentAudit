"""FastAPI-based API for AgentAudit with Pydantic models, CORS, and WebSocket progress.

This is the **primary API** for AgentAudit-LookSec. Use the ``api-fastapi`` CLI command
to start it. The older ``api`` command uses a simpler HTTP server for backward
compatibility.

Storage: SQLite is used for local single-user MVP deployment. PostgreSQL is the
recommended path for multi-user / concurrent deployment.
"""
from __future__ import annotations

import asyncio
import json
import threading
import uuid
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from pydantic import BaseModel, Field, model_validator

from agentaudit.agents.orchestrator import OrchestratorAgent
from agentaudit.agents.review import create_review_agent
from agentaudit.budget import LLMBudgetLedger
from agentaudit.campaign_manager import CampaignManager
from agentaudit.campaign_store import parse_progress_line
from agentaudit.config import load_llm_config, load_role_llm_config
from agentaudit.frontend import render_frontend
from agentaudit.progress import FileProgress
from agentaudit.repo_fetcher import resolve_repository_target
from agentaudit.report import write_audit_result
from agentaudit.scanners.external import _resolve_executable


# --- Pydantic Models ---

class ScanRequest(BaseModel):
    target: str = Field(..., min_length=1, description="Target path or URL to scan")
    scanner_names: list[str] | None = Field(None, alias="scanner_names", description="Scanner names to use")
    mode: str = Field("standard", description="Audit mode: fast/standard/deep/ci/research/manual")
    review: bool = Field(True, description="Run review agent")
    do_validate: bool = Field(True, description="Generate validation artifacts")
    use_llm: bool = Field(False, description="Use LLM for review")
    llm_profile: str | None = Field(None, description="LLM profile name")
    llm_rounds: int = Field(1, ge=1, le=10, description="Number of LLM review rounds")
    llm_top_n: int = Field(20, ge=1, le=100, description="Top N findings to send to LLM")
    budget_soft_cny: float = Field(8.0, ge=0, le=10, description="LLM task soft limit in CNY")
    budget_hard_cny: float = Field(10.0, gt=0, le=10, description="LLM task hard limit in CNY")
    runtime_execute: bool = Field(False, description="Execute Docker runtime probes")

    model_config = {"populate_by_name": True}

    @model_validator(mode="after")
    def validate_budget_limits(self):
        if self.budget_soft_cny > self.budget_hard_cny:
            raise ValueError("budget_soft_cny cannot exceed budget_hard_cny")
        return self


class CampaignCreateRequest(BaseModel):
    preset: str = Field("deep5", description="Built-in campaign preset")
    manifest_path: str | None = Field(None, description="Optional explicit ten-target manifest")
    name: str = Field("Deep-5 formal ten-target deep audit", min_length=1)
    mode: str = Field("research")
    use_llm: bool = Field(False)
    confirm_paid_run: bool = Field(False)
    llm_profile: str = Field("deepseek")
    llm_rounds: int = Field(3, ge=1, le=10)
    llm_top_n: int = Field(5, ge=1, le=100)
    budget_soft_cny: float = Field(40.0, ge=0)
    budget_hard_cny: float = Field(50.0, gt=0)

    @model_validator(mode="after")
    def validate_deep5_configuration(self):
        if self.preset != "deep5" and not self.manifest_path:
            raise ValueError("Only the deep5 preset or an explicit manifest is supported.")
        if self.budget_soft_cny > self.budget_hard_cny:
            raise ValueError("budget_soft_cny cannot exceed budget_hard_cny")
        if self.mode != "research":
            raise ValueError("Deep-5 campaigns require research mode.")
        if self.llm_profile != "deepseek":
            raise ValueError("Deep-5 campaigns require the DeepSeek official profile.")
        return self


class CampaignBudgetUpdateRequest(BaseModel):
    budget_soft_cny: float = Field(..., ge=0)
    budget_hard_cny: float = Field(..., gt=0)

    @model_validator(mode="after")
    def validate_budget_limits(self):
        if self.budget_soft_cny > self.budget_hard_cny:
            raise ValueError("budget_soft_cny cannot exceed budget_hard_cny")
        return self


class TaskStatusResponse(BaseModel):
    task_id: str
    status: str
    created_at: str
    updated_at: str
    target: str
    output_dir: str
    scanner_names: list[str] | None = None
    mode: str = "standard"
    review: bool = True
    do_validate: bool = True
    use_llm: bool = False
    llm_profile: str | None = None
    llm_rounds: int = 1
    llm_top_n: int = 20
    budget_soft_cny: float = 8.0
    budget_hard_cny: float = 10.0
    runtime_execute: bool = False
    message: str = ""
    reports: dict[str, str] = {}
    summary: dict[str, Any] = {}


class ToolStatusResponse(BaseModel):
    generated_at: str
    tools: dict[str, Any]
    llm_profiles: dict[str, Any]
    llm_roles: dict[str, Any]
    notes: list[str]


class HealthResponse(BaseModel):
    status: str
    time: str


# --- Task State ---

class _TaskState:
    def __init__(self, **kwargs: Any) -> None:
        self.__dict__.update(kwargs)

    def to_dict(self) -> dict[str, Any]:
        return dict(self.__dict__)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _create_task(payload: dict[str, Any], tasks_dir: Path) -> _TaskState:
    task_id = uuid.uuid4().hex[:12]
    output_dir = tasks_dir / task_id / "report"
    output_dir.mkdir(parents=True, exist_ok=True)
    now = _now()
    state = _TaskState(
        task_id=task_id,
        status="queued",
        created_at=now,
        updated_at=now,
        target=str(payload.get("target") or "").strip(),
        output_dir=str(output_dir),
        scanner_names=payload.get("scanner_names"),
        mode=str(payload.get("mode") or "standard"),
        review=bool(payload.get("review", True)),
        do_validate=(
            bool(payload["do_validate"])
            if "do_validate" in payload
            else bool(payload.get("validate", True))
        ),
        use_llm=bool(payload.get("use_llm") or payload.get("llm", False)),
        llm_profile=payload.get("llm_profile"),
        llm_rounds=int(payload.get("llm_rounds", 1)),
        llm_top_n=int(payload.get("llm_top_n", 20)),
        budget_soft_cny=float(payload.get("budget_soft_cny", 8.0)),
        budget_hard_cny=float(payload.get("budget_hard_cny", 10.0)),
        runtime_execute=bool(payload.get("runtime_execute", False)),
        message="",
        reports={},
        summary={},
    )
    _save_task(state, tasks_dir)
    return state


def _save_task(state: _TaskState, tasks_dir: Path) -> None:
    state.updated_at = _now()
    task_dir = tasks_dir / state.task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    (task_dir / "state.json").write_text(
        json.dumps(state.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _load_tasks(tasks_dir: Path) -> dict[str, _TaskState]:
    tasks: dict[str, _TaskState] = {}
    for state_path in tasks_dir.glob("*/state.json"):
        try:
            data = json.loads(state_path.read_text(encoding="utf-8"))
            state = _TaskState(**data)
            tasks[state.task_id] = state
        except Exception:
            continue
    return tasks


def _run_task(state: _TaskState, tasks_dir: Path) -> None:
    events = FileProgress(tasks_dir / state.task_id / "events.jsonl")
    state.status = "running"
    state.message = "Task started."
    _save_task(state, tasks_dir)
    events("backend-agent", "started", f"Task {state.task_id} started.")

    try:
        resolved = resolve_repository_target(state.target)
        output_dir = Path(state.output_dir)
        budget_ledger = LLMBudgetLedger(
            soft_limit_cny=state.budget_soft_cny,
            hard_limit_cny=state.budget_hard_cny,
            log_path=output_dir / "llm-usage.jsonl",
        )
        audit = OrchestratorAgent(
            review_agent=create_review_agent(
                state.use_llm,
                state.llm_profile,
                state.llm_rounds,
                state.llm_top_n,
                budget_ledger=budget_ledger,
            ),
            progress=events,
            budget_soft=state.budget_soft_cny,
            budget_hard=state.budget_hard_cny,
            reward_log_path=output_dir / "agent-reward.jsonl",
            llm_budget_ledger=budget_ledger,
            retriever=_load_retriever(),
            checkpoint_dir=output_dir / "checkpoints",
        ).audit(
            resolved.path,
            scanner_names=state.scanner_names,
            mode=state.mode,
            review=state.review,
            validate=state.do_validate,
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
            "critical": sum(item.severity.lower() == "critical" for item in audit.findings),
            "high": sum(item.severity.lower() == "high" for item in audit.findings),
            "priority": sum(item.metadata.get("triage_tier") == "priority" for item in audit.findings),
            "verified_or_confirmed": sum(
                graph.decision in {"Verified", "Confirmed"} for graph in audit.evidence_graphs
            ),
            "llm_cost_cny": audit.llm_budget.get("total_cost_cny", 0.0),
        }
        events("backend-agent", "completed", state.message)
    except Exception as exc:
        state.status = "failed"
        state.message = str(exc)
        events("backend-agent", "failed", str(exc))
    finally:
        _save_task(state, tasks_dir)


def _tool_status() -> dict[str, Any]:
    llm_profiles = {}
    for profile in ["xfyun", "siliconflow", "deepseek", "default"]:
        try:
            config = load_llm_config(enabled=True, profile=profile)
            llm_profiles[profile] = {
                "provider": config.provider,
                "base_url": config.base_url,
                "model": config.model,
                "api_key": "configured" if config.api_key else "missing",
                "ready": config.is_ready,
            }
        except Exception as exc:
            llm_profiles[profile] = {
                "provider": "unknown",
                "base_url": "",
                "model": "",
                "api_key": "error",
                "ready": False,
                "error": str(exc)[:200],
            }
    llm_roles = {}
    for role in ["auditor", "critic", "judge"]:
        try:
            config = load_role_llm_config(role, enabled=True)
            llm_roles[role] = {
                "profile": config.profile,
                "provider": config.provider,
                "model": config.model,
                "ready": config.is_ready,
            }
        except Exception as exc:
            llm_roles[role] = {
                "profile": "unknown",
                "provider": "unknown",
                "model": "",
                "ready": False,
                "error": str(exc)[:200],
            }
    tools = {}
    for name in [
        "semgrep", "bandit", "pip-audit", "gitleaks", "osv-scanner", "codeql",
        "joern-parse", "trivy", "syft", "grype", "nuclei", "npm", "composer",
        "gosec", "trufflehog", "npx", "docker",
    ]:
        try:
            if name == "docker":
                path = _resolve_docker()
            else:
                path = _resolve_executable(name)
            tools[name] = {"available": bool(path), "path": path or ""}
        except PermissionError:
            tools[name] = {"available": False, "path": "", "error": "Permission denied while checking path"}
        except OSError as exc:
            tools[name] = {"available": False, "path": "", "error": f"OS error: {exc}"}
        except Exception as exc:
            tools[name] = {"available": False, "path": "", "error": str(exc)[:200]}
    return {
        "generated_at": _now(),
        "tools": tools,
        "llm_profiles": llm_profiles,
        "llm_roles": llm_roles,
        "notes": [
            "CodeQL requires query packs or network pack download for database analyze.",
            "Joern is intentionally limited by AGENTAUDIT_JOERN_MAX_SOURCE_FILES for large real-world projects.",
            "SQLite is used for local MVP storage. PostgreSQL recommended for multi-user deployment.",
        ],
    }


def _load_retriever():
    """Load the same optional FAISS retriever used by the CLI scan path."""

    from agentaudit.knowledge.retriever import NullRetriever

    try:
        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available

        index_path = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "index"
        if is_available() and (index_path / "meta.json").exists():
            return FaissRetriever(index_path)
    except Exception:
        pass
    return NullRetriever()


def _resolve_docker() -> str | None:
    import shutil
    try:
        found = shutil.which("docker")
    except (PermissionError, OSError):
        found = None
    if found:
        return found
    candidates = [
        Path("C:/Users/yayag/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe"),
        Path("C:/Program Files/Docker/Docker/resources/bin/docker.exe"),
    ]
    for candidate in candidates:
        try:
            if candidate.exists():
                return str(candidate)
        except (PermissionError, OSError):
            continue
    return None


# --- FastAPI App ---

def _discover_experiment_runs(project_root: Path) -> list[dict[str, Any]]:
    """Discover completed CLI batch runs without importing them into task storage."""
    results_root = (project_root / "experiments" / "results").resolve()
    if not results_root.exists():
        return []
    runs: list[dict[str, Any]] = []
    for report_path in results_root.glob("*/*/batch-report.json"):
        try:
            data = json.loads(report_path.read_text(encoding="utf-8"))
            run_dir = report_path.parent.resolve()
            relative = run_dir.relative_to(results_root)
            if len(relative.parts) != 2:
                continue
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        campaign, run_name = relative.parts
        formats = {
            name: f"/api/experiments/runs/{campaign}/{run_name}/files/{filename}"
            for name, filename in {
                "html": "batch-report.html",
                "json": "batch-report.json",
                "markdown": "batch-report.md",
            }.items()
            if (run_dir / filename).exists()
        }
        budget = data.get("llm_budget", {}) or {}
        runs.append({
            "run_id": relative.as_posix(),
            "campaign": campaign,
            "run_name": run_name,
            "generated_at": data.get("generated_at", ""),
            "total_targets": int(data.get("total_targets", 0)),
            "scanned_targets": int(data.get("scanned_targets", 0)),
            "failed_targets": int(data.get("failed_targets", 0)),
            "total_findings": int(data.get("total_findings", 0)),
            "llm_calls": int(budget.get("total_calls", 0)),
            "llm_cost_cny": float(budget.get("total_cost_cny", 0.0)),
            "reports": formats,
        })
    return sorted(runs, key=lambda item: (item["generated_at"], item["run_id"]), reverse=True)


def create_app(
    workdir: Path | None = None,
    project_root: Path | None = None,
    campaign_manager: CampaignManager | None = None,
) -> FastAPI:
    if workdir is None:
        workdir = Path("reports/api")
    if project_root is None:
        project_root = Path(__file__).resolve().parents[2]
    project_root = project_root.resolve()
    tasks_dir = workdir.resolve() / "tasks"
    tasks_dir.mkdir(parents=True, exist_ok=True)
    if campaign_manager is None:
        campaign_manager = CampaignManager(workdir.resolve() / "campaigns", project_root)
    campaign_manager.reconcile()

    def _campaign_payload(state) -> dict[str, Any]:
        campaign_dir = campaign_manager.store.campaign_dir(state.campaign_id)
        ledger = LLMBudgetLedger(
            state.budget_soft_cny,
            state.budget_hard_cny,
            campaign_dir / "llm-campaign-usage.jsonl",
            limits_path=campaign_dir / "budget-limits.json",
        )
        summary = ledger.summary()
        payload = state.to_dict()
        payload["budget_soft_cny"] = summary["soft_limit_cny"]
        payload["budget_hard_cny"] = summary["hard_limit_cny"]
        payload["budget_spent_cny"] = summary["total_cost_cny"]
        payload["llm_budget"] = summary
        return payload

    _tasks: dict[str, _TaskState] = _load_tasks(tasks_dir)
    _lock = threading.Lock()

    app = FastAPI(
        title="AgentAudit API",
        description="AgentAudit-LookSec Security Audit System API",
        version="1.0.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    async def frontend_home():
        return HTMLResponse(render_frontend())

    @app.get("/api/health", response_model=HealthResponse)
    async def health_check():
        return HealthResponse(status="ok", time=_now())

    @app.get("/api/tools/status", response_model=ToolStatusResponse)
    async def get_tool_status():
        return ToolStatusResponse(**_tool_status())

    @app.get("/api/storage/info")
    async def get_storage_info():
        """Return storage engine info. SQLite for local MVP, PostgreSQL for multi-user."""
        return {
            "engine": "sqlite",
            "path": str(workdir.resolve() / "audit.db"),
            "note": "SQLite for local MVP. PostgreSQL recommended for multi-user deployment.",
        }

    @app.get("/api/config/modes")
    async def get_config_modes():
        """Return available audit modes with descriptions."""
        return {
            "modes": [
                {"name": "fast", "description": "Quick scan: rules + Semgrep + Gitleaks + OSV. No LLM, no review. For small projects and demos."},
                {"name": "standard", "description": "Balanced: SAST + RAG + heuristic review + evidence graph. For regular open-source projects."},
                {"name": "deep", "description": "Deep verification: supports explicit CodeQL/Joern, optional Auditor-Critic-Judge review, and MCTS evidence search."},
                {"name": "ci", "description": "CI mode: fast scan + SARIF output for GitHub Actions PR integration."},
                {"name": "research", "description": "Research mode: records all tool calls, reward logs, and iteration traces. For experiments and ablation studies."},
                {"name": "manual", "description": "Manual assist: interactive confirmation for dangerous operations. For complex projects requiring human oversight."},
            ]
        }

    @app.get("/api/experiments/protocols")
    async def get_experiment_protocols():
        """Return the experiment protocol configuration."""
        protocol_path = Path(__file__).resolve().parents[2] / "experiments" / "protocol.json"
        if not protocol_path.exists():
            return {"error": "Protocol file not found", "path": str(protocol_path)}
        try:
            return json.loads(protocol_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            return {"error": str(exc)}

    @app.get("/api/experiments/runs")
    async def get_experiment_runs():
        return {"runs": _discover_experiment_runs(project_root)}

    @app.get("/api/experiments/runs/{campaign}/{run_name}/report/{format}")
    async def get_experiment_report(campaign: str, run_name: str, format: str):
        filenames = {
            "html": "batch-report.html",
            "json": "batch-report.json",
            "markdown": "batch-report.md",
        }
        filename = filenames.get(format)
        if filename is None:
            raise HTTPException(status_code=404, detail="Unsupported experiment report format")
        results_root = (project_root / "experiments" / "results").resolve()
        path = (results_root / campaign / run_name / filename).resolve()
        try:
            path.relative_to(results_root)
        except ValueError:
            raise HTTPException(status_code=404, detail="Experiment report not found")
        if not path.exists() or not path.is_file():
            raise HTTPException(status_code=404, detail="Experiment report not found")
        media_types = {
            "html": "text/html; charset=utf-8",
            "json": "application/json; charset=utf-8",
            "markdown": "text/markdown; charset=utf-8",
        }
        return Response(content=path.read_bytes(), media_type=media_types[format])

    @app.get("/api/experiments/runs/{campaign}/{run_name}/files/{artifact_path:path}")
    async def get_experiment_file(campaign: str, run_name: str, artifact_path: str):
        """Serve batch summaries, per-target reports, and linked artifacts safely."""
        results_root = (project_root / "experiments" / "results").resolve()
        run_dir = (results_root / campaign / run_name).resolve()
        path = (run_dir / artifact_path).resolve()
        try:
            run_dir.relative_to(results_root)
            path.relative_to(run_dir)
        except ValueError:
            raise HTTPException(status_code=404, detail="Experiment artifact not found")
        if not path.exists() or not path.is_file():
            raise HTTPException(status_code=404, detail="Experiment artifact not found")
        if path.name == "audit-report.html":
            json_path = path.with_name("audit-report.json")
            if json_path.exists():
                try:
                    from agentaudit.html_report import render_html_report

                    data = json.loads(json_path.read_text(encoding="utf-8"))
                    return HTMLResponse(render_html_report(data))
                except (OSError, json.JSONDecodeError):
                    pass
        if path.name == "batch-report.html":
            json_path = path.with_name("batch-report.json")
            if json_path.exists():
                try:
                    from agentaudit.batch import render_batch_html_from_data

                    data = json.loads(json_path.read_text(encoding="utf-8"))
                    return HTMLResponse(render_batch_html_from_data(data))
                except (OSError, TypeError, json.JSONDecodeError):
                    pass
        media_types = {
            ".html": "text/html; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".md": "text/markdown; charset=utf-8",
            ".pdf": "application/pdf",
            ".sarif": "application/json; charset=utf-8",
            ".jsonl": "application/x-ndjson; charset=utf-8",
            ".txt": "text/plain; charset=utf-8",
        }
        return Response(content=path.read_bytes(), media_type=media_types.get(path.suffix.lower(), "application/octet-stream"))

    @app.get("/api/knowledge/status")
    async def get_knowledge_status():
        """Return knowledge base status: index info and available sources."""
        knowledge_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge"
        index_dir = knowledge_dir / "index"
        index_meta_path = index_dir / "meta.json"
        index_info = {}
        if index_meta_path.exists():
            try:
                index_info = json.loads(index_meta_path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                index_info = {"exists": True, "error": "cannot read meta.json"}

        sources = {}
        for source_name in ["cwe", "owasp", "cve", "memory"]:
            source_dir = knowledge_dir / source_name
            if source_dir.exists():
                if source_name == "cwe":
                    files = list(source_dir.glob("*.xml")) + list(source_dir.glob("*.zip"))
                else:
                    files = list(source_dir.glob("*.json")) + list(source_dir.glob("*.html"))
                sources[source_name] = {"available": True, "file_count": len(files)}
            else:
                sources[source_name] = {"available": False, "file_count": 0}

        return {
            "index": {
                "exists": index_dir.exists(),
                "info": index_info,
            },
            "sources": sources,
        }

    @app.get("/api/tasks")
    async def list_tasks():
        with _lock:
            return {"tasks": [s.to_dict() for s in sorted(_tasks.values(), key=lambda t: t.created_at, reverse=True)]}

    @app.get("/api/campaigns")
    async def list_campaigns():
        campaign_manager.reconcile()
        return {
            "campaigns": [
                _campaign_payload(state)
                for state in campaign_manager.store.list()
            ],
        }

    @app.post("/api/campaigns", status_code=202)
    async def create_campaign(request: CampaignCreateRequest):
        if request.use_llm and not request.confirm_paid_run:
            raise HTTPException(
                status_code=400,
                detail="confirm_paid_run must be true before a paid DeepSeek campaign starts.",
            )
        manifest = (
            Path(request.manifest_path).expanduser()
            if request.manifest_path
            else project_root / "targets" / "evaluation-deep-5-pairs.json"
        )
        if not manifest.is_absolute():
            manifest = project_root / manifest
        try:
            state = campaign_manager.create_deep5(
                manifest,
                name=request.name,
                use_llm=request.use_llm,
                confirm_paid_run=request.confirm_paid_run,
                budget_soft_cny=request.budget_soft_cny,
                budget_hard_cny=request.budget_hard_cny,
            )
            return campaign_manager.start(state.campaign_id).to_dict()
        except (OSError, ValueError) as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/api/campaigns/{campaign_id}")
    async def get_campaign(campaign_id: str):
        state = campaign_manager.store.load(campaign_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Campaign not found")
        return _campaign_payload(state)

    @app.post("/api/campaigns/{campaign_id}/pause")
    async def pause_campaign(campaign_id: str):
        try:
            return campaign_manager.request_pause(campaign_id).to_dict()
        except KeyError:
            raise HTTPException(status_code=404, detail="Campaign not found")
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.post("/api/campaigns/{campaign_id}/resume")
    async def resume_campaign(campaign_id: str):
        try:
            return campaign_manager.resume(campaign_id).to_dict()
        except KeyError:
            raise HTTPException(status_code=404, detail="Campaign not found")
        except (OSError, ValueError) as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.patch("/api/campaigns/{campaign_id}/budget")
    async def update_campaign_budget(
        campaign_id: str,
        request: CampaignBudgetUpdateRequest,
    ):
        try:
            return campaign_manager.increase_budget(
                campaign_id,
                request.budget_soft_cny,
                request.budget_hard_cny,
            ).to_dict()
        except KeyError:
            raise HTTPException(status_code=404, detail="Campaign not found")
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/api/campaigns/{campaign_id}/events")
    async def get_campaign_events(
        campaign_id: str,
        offset: int = 0,
        target_offset: int = 0,
    ):
        state = campaign_manager.store.load(campaign_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Campaign not found")
        events, next_offset = campaign_manager.store.read_events(campaign_id, offset)
        next_target_offset = max(0, target_offset)
        if state.current_target:
            events_path = (
                campaign_manager.store.campaign_dir(campaign_id)
                / "targets"
                / state.current_target
                / "events.jsonl"
            )
            if events_path.exists():
                try:
                    lines = events_path.read_text(
                        encoding="utf-8",
                        errors="ignore",
                    ).splitlines()
                    start = max(0, target_offset)
                    events.extend(
                        parse_progress_line(line, campaign_id, state.current_target)
                        for line in lines[start:]
                        if line.strip()
                    )
                    next_target_offset = len(lines)
                except OSError:
                    pass
        return {
            "events": events,
            "next_offset": next_offset,
            "next_target_offset": next_target_offset,
            "campaign": _campaign_payload(state),
        }

    def _campaign_report_response(campaign_id: str, report_path: str, format: str):
        campaign_dir = campaign_manager.store.campaign_dir(campaign_id).resolve()
        path = Path(report_path).resolve()
        try:
            path.relative_to(campaign_dir)
        except ValueError:
            raise HTTPException(status_code=404, detail="Campaign report not found")
        if not path.exists() or not path.is_file():
            raise HTTPException(status_code=404, detail="Campaign report not found")
        media_types = {
            "html": "text/html; charset=utf-8",
            "json": "application/json; charset=utf-8",
            "markdown": "text/markdown; charset=utf-8",
            "pdf": "application/pdf",
            "sarif": "application/json; charset=utf-8",
        }
        if format not in media_types:
            raise HTTPException(status_code=404, detail="Unsupported report format")
        if format == "html" and path.name == "audit-report.html":
            json_path = path.with_name("audit-report.json")
            if json_path.exists():
                try:
                    from agentaudit.html_report import render_html_report

                    return HTMLResponse(
                        render_html_report(json.loads(json_path.read_text(encoding="utf-8")))
                    )
                except (OSError, json.JSONDecodeError):
                    pass
        return Response(content=path.read_bytes(), media_type=media_types[format])

    @app.get("/api/campaigns/{campaign_id}/reports/{format}")
    async def get_campaign_report(campaign_id: str, format: str):
        state = campaign_manager.store.load(campaign_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Campaign not found")
        report_path = state.reports.get(format)
        if not report_path:
            raise HTTPException(status_code=404, detail="Campaign report not available")
        return _campaign_report_response(campaign_id, report_path, format)

    @app.get("/api/campaigns/{campaign_id}/targets/{target_slug}/reports/{format}")
    async def get_campaign_target_report(
        campaign_id: str,
        target_slug: str,
        format: str,
    ):
        state = campaign_manager.store.load(campaign_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Campaign not found")
        target = next((item for item in state.targets if item.slug == target_slug), None)
        if target is None:
            raise HTTPException(status_code=404, detail="Campaign target not found")
        report_path = target.reports.get(format)
        if not report_path:
            raise HTTPException(status_code=404, detail="Target report not available")
        return _campaign_report_response(campaign_id, report_path, format)

    @app.post("/api/tasks", status_code=202)
    async def create_task(request: ScanRequest):
        payload = request.model_dump(by_alias=True)
        try:
            state = _create_task(payload, tasks_dir)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        with _lock:
            _tasks[state.task_id] = state
        thread = threading.Thread(target=_run_task, args=(state, tasks_dir), daemon=True)
        thread.start()
        return state.to_dict()

    @app.get("/api/tasks/{task_id}")
    async def get_task(task_id: str):
        with _lock:
            state = _tasks.get(task_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return state.to_dict()

    @app.get("/api/tasks/{task_id}/events", response_class=PlainTextResponse)
    async def get_task_events(task_id: str):
        events_path = tasks_dir / task_id / "events.jsonl"
        if not events_path.exists():
            return ""
        try:
            return events_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            return ""

    @app.get("/api/tasks/{task_id}/report/{format}")
    async def get_task_report(task_id: str, format: str):
        with _lock:
            state = _tasks.get(task_id)
        if state is None:
            raise HTTPException(status_code=404, detail="Task not found")
        report_path = state.reports.get(format)
        if not report_path:
            raise HTTPException(status_code=404, detail="Report not available")
        path = Path(report_path)
        if not path.exists():
            raise HTTPException(status_code=404, detail="Report file not found")
        if format == "html":
            json_path = path.with_name("audit-report.json")
            if json_path.exists():
                try:
                    from agentaudit.html_report import render_html_report

                    data = json.loads(json_path.read_text(encoding="utf-8"))
                    return HTMLResponse(render_html_report(data))
                except (OSError, json.JSONDecodeError):
                    pass
        content_types = {
            "html": "text/html; charset=utf-8",
            "markdown": "text/markdown; charset=utf-8",
            "json": "application/json; charset=utf-8",
            "pdf": "application/pdf",
            "sarif": "application/json; charset=utf-8",
        }
        return Response(
            content=path.read_bytes(),
            media_type=content_types.get(format, "text/plain"),
        )

    @app.websocket("/ws/tasks/{task_id}/progress")
    async def websocket_task_progress(websocket: WebSocket, task_id: str):
        await websocket.accept()
        events_path = tasks_dir / task_id / "events.jsonl"
        offset = 0
        try:
            while True:
                if events_path.exists():
                    try:
                        text = events_path.read_text(encoding="utf-8", errors="ignore")
                        lines = text.strip().split("\n")
                        new_lines = lines[offset:]
                        for line in new_lines:
                            if line.strip():
                                await websocket.send_text(line)
                        offset = len(lines)
                    except OSError:
                        pass
                with _lock:
                    state = _tasks.get(task_id)
                if state and state.status in ("completed", "failed"):
                    await websocket.send_text(json.dumps({"event": "done", "status": state.status}))
                    break
                await asyncio.sleep(1)
        except WebSocketDisconnect:
            pass

    @app.websocket("/ws/campaigns/{campaign_id}/progress")
    async def websocket_campaign_progress(websocket: WebSocket, campaign_id: str):
        await websocket.accept()
        event_offset = 0
        target_offsets: dict[str, int] = {}
        try:
            while True:
                state = campaign_manager.store.load(campaign_id)
                if state is None:
                    await websocket.send_json({"type": "error", "detail": "Campaign not found"})
                    break
                events, event_offset = campaign_manager.store.read_events(
                    campaign_id,
                    event_offset,
                )
                for event in events:
                    await websocket.send_json({"type": "event", "event": event})
                current = next(
                    (item for item in state.targets if item.slug == state.current_target),
                    None,
                )
                if current is not None:
                    events_path = (
                        campaign_manager.store.campaign_dir(campaign_id)
                        / "targets"
                        / current.slug
                        / "events.jsonl"
                    )
                    if events_path.exists():
                        lines = events_path.read_text(
                            encoding="utf-8",
                            errors="ignore",
                        ).splitlines()
                        start = target_offsets.get(current.slug, 0)
                        for line in lines[start:]:
                            if line.strip():
                                await websocket.send_json(
                                    {
                                        "type": "event",
                                        "event": parse_progress_line(
                                            line,
                                            campaign_id,
                                            current.slug,
                                        ),
                                    }
                                )
                        target_offsets[current.slug] = len(lines)
                await websocket.send_json(
                    {"type": "state", "campaign": _campaign_payload(state)}
                )
                if state.is_final:
                    await websocket.send_json({"type": "done", "status": state.status})
                    break
                await asyncio.sleep(1)
        except (OSError, WebSocketDisconnect):
            pass

    return app


def serve_fastapi_api(workdir: Path, host: str = "127.0.0.1", port: int = 8766) -> int:
    import uvicorn
    app = create_app(workdir)
    uvicorn.run(app, host=host, port=port)
    return 0
