from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.request
import yaml
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from agentaudit.models import Finding, RepositoryProfile, SourceFile, ValidationResult
from agentaudit.process import run_managed_process


DEFAULT_PORT = 8000
_RUNTIME_THREAD_LOCKS: dict[str, threading.Lock] = {}
_RUNTIME_THREAD_LOCKS_GUARD = threading.Lock()


class RuntimeBusyError(RuntimeError):
    """Raised when another scan is already running this target service."""


def _env_int(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, str(default)))
    except (TypeError, ValueError):
        return default


def detect_runtime(
    root: Path,
    source_files: list[SourceFile],
    dependency_files: list[str],
    frameworks: list[str],
    entry_points: list[dict[str, Any]],
) -> dict[str, Any]:
    go_runtime = _detect_go_runtime(root)
    if go_runtime:
        return go_runtime

    dockerfile = _first_existing(root, ["Dockerfile", "dockerfile"])
    compose_file = _first_existing(root, ["docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"])
    if compose_file:
        return _profile(
            kind="compose",
            framework=_framework(frameworks),
            start_command=f"docker compose -f {compose_file.name} up --build",
            port=_guess_port(root, DEFAULT_PORT),
            confidence="High",
            evidence=[f"Found project compose file: {compose_file.name}"],
            compose_file=compose_file.name,
        )
    if dockerfile:
        port = _guess_port(root, DEFAULT_PORT)
        return _profile(
            kind="dockerfile",
            framework=_framework(frameworks),
            start_command=f"docker build -t agentaudit-target . && docker run --rm -p {port}:{port} agentaudit-target",
            port=port,
            confidence="High",
            evidence=[f"Found project Dockerfile: {dockerfile.name}"],
            dockerfile=dockerfile.name,
        )

    package_json = root / "package.json"
    if package_json.exists():
        node_profile = _detect_node_runtime(root, package_json, frameworks)
        if node_profile:
            return node_profile

    if (root / "manage.py").exists() or "Django" in frameworks:
        return _profile(
            kind="python",
            framework="Django",
            start_command="python manage.py runserver 0.0.0.0:8000",
            port=8000,
            confidence="High" if (root / "manage.py").exists() else "Medium",
            evidence=["Found manage.py or Django dependency/code signal."],
        )

    fastapi = _find_fastapi_app(source_files)
    if fastapi:
        return _profile(
            kind="python",
            framework="FastAPI",
            start_command=f"python -m uvicorn {fastapi['module']}:{fastapi['variable']} --host 0.0.0.0 --port 8000",
            port=8000,
            confidence="High",
            evidence=[f"Found FastAPI application: {fastapi['file']}::{fastapi['variable']}"],
            entry=fastapi,
        )

    flask = _find_flask_app(source_files, entry_points)
    if flask:
        module = flask["module"]
        app_target = f"{module}:{flask['factory']}" if flask.get("factory") else module
        return _profile(
            kind="python",
            framework="Flask",
            start_command=f"python -m flask --app {app_target} run --host 0.0.0.0 --port 8000",
            port=8000,
            confidence="High" if flask.get("route_count", 0) else "Medium",
            evidence=[
                f"Found Flask application or route signal: {flask['file']}",
                *(
                    [f"Detected Flask application factory: {flask['factory']}()"]
                    if flask.get("factory")
                    else []
                ),
            ],
            entry=flask,
        )

    if any(file.language == "PHP" for file in source_files):
        web_root = "public" if (root / "public").is_dir() else "."
        is_installable_cms = (root / "install.php").is_file() and (root / "application").is_dir()
        writable_paths = []
        if is_installable_cms:
            for relative in ("runtime", "application/data"):
                if (root / relative).exists():
                    writable_paths.append(f"/app/{relative}")
        return _profile(
            kind="php",
            framework="MacCMS/ThinkPHP" if is_installable_cms else (_framework(frameworks) or "PHP"),
            start_command=f"php -S 0.0.0.0:8000 -t {web_root}",
            port=8000,
            confidence="High" if is_installable_cms else "Medium",
            evidence=[
                f"Found PHP source. Guessed web root: {web_root}",
                *(["Found install.php and application/: enabling an ephemeral writable CMS install sandbox."] if is_installable_cms else []),
            ],
            runtime_adapter="php-install-sandbox" if is_installable_cms else "",
            writable_paths=writable_paths,
        )

    # A Flask dependency alone does not make a Python module an executable web
    # application.  Avoid falling through to ``app.py`` for framework/library
    # source when no instance, factory, or route was discovered above.
    if any(file.language == "Python" for file in source_files) and "Flask" not in frameworks:
        main_file = _first_existing(root, ["app.py", "main.py", "server.py"])
        if main_file:
            return _profile(
                kind="python",
                framework=_framework(frameworks) or "Python",
                start_command=f"python {main_file.name}",
                port=_guess_port(root, 8000),
                confidence="Low",
                evidence=[f"Found possible Python entry file: {main_file.name}"],
            )

    return _profile(
        kind="unknown",
        framework=_framework(frameworks) or "unknown",
        start_command="",
        port=0,
        confidence="Low",
        evidence=["No reliable service startup command was detected."],
    )


def write_runtime_artifacts(profile: RepositoryProfile, output_dir: Path) -> list[str]:
    runtime = profile.runtime or {}
    runtime_dir = output_dir / "runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    artifacts: list[str] = []

    profile_path = runtime_dir / "runtime-profile.json"
    if not profile_path.exists():
        profile_path.write_text(json.dumps(runtime, ensure_ascii=False, indent=2), encoding="utf-8")
    artifacts.append(str(profile_path))

    if runtime.get("kind") == "unknown":
        return artifacts

    dockerfile_path = runtime_dir / "Dockerfile.agentaudit"
    if not dockerfile_path.exists():
        dockerfile_path.write_text(_render_dockerfile(profile), encoding="utf-8")
    artifacts.append(str(dockerfile_path))

    compose_path = runtime_dir / "docker-compose.agentaudit.yml"
    if not compose_path.exists():
        compose_path.write_text(_render_compose(profile, runtime_dir), encoding="utf-8")
    artifacts.append(str(compose_path))

    run_path = runtime_dir / "run_runtime.ps1"
    if not run_path.exists():
        run_path.write_text(_render_run_script(profile), encoding="utf-8")
    artifacts.append(str(run_path))

    probe_path = runtime_dir / "probe_runtime.py"
    if not probe_path.exists():
        probe_path.write_text(_render_probe_script(), encoding="utf-8")
    artifacts.append(str(probe_path))
    return artifacts


class RuntimeValidationPlanner:
    name = "runtime-validation-planner"

    def generate(self, profile: RepositoryProfile, findings: list[Finding], output_dir: Path) -> list[ValidationResult]:
        artifacts = write_runtime_artifacts(profile, output_dir)
        runtime = profile.runtime or {}
        if runtime.get("kind") == "unknown":
            return []

        base_url = f"http://127.0.0.1:{runtime.get('port') or DEFAULT_PORT}"
        results: list[ValidationResult] = []
        for finding in findings:
            payloads = _payloads_for_finding(finding)
            if not payloads:
                continue
            endpoints = _candidate_probe_targets_for_finding(profile, finding)
            results.append(
                ValidationResult(
                    finding_id=finding.finding_id,
                    validator=self.name,
                    status="prepared",
                    validation_type="real_service_http_reachability_plan",
                    safety_level="sandboxed-non-destructive",
                    summary=(
                        "Generated Docker runtime artifacts and a real-service HTTP reachability plan. "
                        "Use --runtime-execute to build the image, start the service, run probes, and collect evidence."
                    ),
                    evidence=[
                        f"Runtime: {runtime.get('kind')} / {runtime.get('framework')}",
                        f"Startup command: {runtime.get('start_command') or 'not detected'}",
                        f"Candidate endpoints: {', '.join(f'{method} {path}' for method, path in endpoints[:8]) if endpoints else 'GET /'}",
                    ],
                    steps=[
                        "Confirm Docker Desktop is running.",
                        "Build and run the generated runtime image.",
                        f"Wait until {base_url} accepts TCP connections.",
                        "Send harmless HTTP probes to candidate business endpoints and record status, body preview, and logs.",
                    ],
                    artifacts=artifacts,
                    payloads=[
                        f"{method} {path} :: {payload if method == 'GET' else '[no payload; reachability only]'}"
                        for method, path in endpoints[:6]
                        for payload in payloads[:1]
                    ],
                    limitations=[
                        "This plan is non-destructive and uses harmless payloads.",
                        "Projects that need databases, queues, migrations, or third-party secrets may need compose edits first.",
                    ],
                )
            )
        return results


class RuntimeProbeExecutor:
    name = "runtime-probe-executor"

    def __init__(
        self,
        timeout_seconds: int = 240,
        health_wait_seconds: int = 120,
        max_probe_findings: int | None = None,
    ) -> None:
        self.timeout_seconds = timeout_seconds
        self.health_wait_seconds = health_wait_seconds
        self.max_probe_findings = max(
            1,
            max_probe_findings
            if max_probe_findings is not None
            else _env_int("AGENTAUDIT_RUNTIME_MAX_FINDINGS", 20),
        )

    def _build_timeout(self, runtime: dict[str, Any]) -> int:
        """Go projects need longer build timeouts due to compilation."""
        if runtime.get("kind") == "go":
            return max(self.timeout_seconds, 900)
        return self.timeout_seconds

    def _startup_wait_seconds(self, runtime: dict[str, Any]) -> int:
        """Allow first-start Go compilation without weakening other runtime limits."""
        if runtime.get("kind") == "go":
            return min(self._build_timeout(runtime), max(self.health_wait_seconds, 600))
        return min(self.timeout_seconds, self.health_wait_seconds)

    def execute(self, profile: RepositoryProfile, findings: list[Finding], output_dir: Path) -> list[ValidationResult]:
        """Run at most one runtime session for a target across all processes."""
        try:
            with _project_runtime_lock(profile.root):
                return self._execute_unlocked(profile, findings, output_dir)
        except RuntimeBusyError as exc:
            artifacts = write_runtime_artifacts(profile, output_dir)
            runtime_dir = output_dir / "runtime"
            execution_path = runtime_dir / "runtime-execution.json"
            logs_path = runtime_dir / "docker-logs.txt"
            event = {
                "step": "runtime-project-lock",
                "status": "skipped",
                "message": str(exc),
            }
            execution_path.write_text(json.dumps([event], ensure_ascii=False, indent=2), encoding="utf-8")
            logs_path.write_text(f"{exc}\n", encoding="utf-8")
            artifacts.extend([str(execution_path), str(logs_path)])
            dynamic_findings = [finding for finding in findings if _payloads_for_finding(finding)]
            return self._failure_results(
                dynamic_findings,
                str(exc),
                artifacts,
                [event],
            )

    def _execute_unlocked(self, profile: RepositoryProfile, findings: list[Finding], output_dir: Path) -> list[ValidationResult]:
        runtime = profile.runtime or {}
        if runtime.get("kind") == "unknown":
            return []
        all_dynamic_findings = [finding for finding in findings if _payloads_for_finding(finding)]
        dynamic_findings = all_dynamic_findings[: self.max_probe_findings]

        artifacts = write_runtime_artifacts(profile, output_dir)
        runtime_dir = output_dir / "runtime"
        execution_path = runtime_dir / "runtime-execution.json"
        logs_path = runtime_dir / "docker-logs.txt"
        artifacts.extend([str(execution_path), str(logs_path)])

        docker = docker_executable()
        if not docker:
            execution_path.write_text(
                json.dumps([{"step": "docker-detect", "status": "skipped", "message": "Docker CLI was not found."}], ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            logs_path.write_text("Docker CLI was not found; no container logs were collected.\n", encoding="utf-8")
            return [
                self._result(
                    finding,
                    "skipped",
                    "Docker CLI was not found. Runtime execution was skipped.",
                    artifacts,
                    [],
                    ["Install Docker CLI or add it to PATH, then rerun with --runtime-execute."],
                )
                for finding in dynamic_findings
            ]

        image_tag = _image_tag(profile.root)
        container_name = f"{image_tag}-runtime-{os.getpid()}-{int(time.time())}"
        project_key = image_tag.removeprefix("agentaudit-target-")
        compose_project = f"{image_tag.replace('-', '')[:30]}runtime"
        container_port = int(runtime.get("port") or DEFAULT_PORT)
        host_port = _select_host_port(container_port)
        base_url = f"http://127.0.0.1:{host_port}"
        dockerfile_path = runtime_dir / "Dockerfile.agentaudit"
        events: list[dict[str, Any]] = []
        if len(all_dynamic_findings) > len(dynamic_findings):
            events.append({
                "step": "runtime-probe-limit",
                "eligible_findings": len(all_dynamic_findings),
                "selected_findings": len(dynamic_findings),
                "limit": self.max_probe_findings,
                "message": "Runtime probes were limited to the highest-ranked eligible findings.",
            })
        container_created = False
        image_built = False
        compose_started = False
        uses_compose = runtime.get("kind") == "compose"
        compose_file = _runtime_compose_file(profile)
        # A published localhost port needs Docker's normal bridge networking.
        # `internal` remains available for build/start-only isolation, but cannot
        # provide a meaningful host-side HTTP probe.
        network_mode = os.environ.get("AGENTAUDIT_DOCKER_NETWORK_MODE", "bridge").strip().lower()
        isolated_network = ""

        try:
            _cleanup_managed_runtime_containers(docker, project_key, events)
            if network_mode not in {"bridge", "internal", "none"}:
                events.append({"step": "network-config", "status": "warning", "message": f"Unknown network mode '{network_mode}', using bridge."})
                network_mode = "bridge"
            if network_mode == "none":
                events.append({
                    "step": "network-config",
                    "status": "skipped",
                    "message": "Docker network mode 'none' disables networking and cannot support host HTTP probes. Use bridge for runtime verification or internal for isolated build/start checks.",
                })
                return self._failure_results(
                    dynamic_findings,
                    "Docker network mode 'none' is incompatible with HTTP probe validation. No container was started.",
                    artifacts,
                    events,
                )
            if network_mode == "internal" and not uses_compose:
                isolated_network = f"audit-net-{os.getpid()}-{int(time.time())}"
                net_create = _run_process([docker, "network", "create", "--internal", "--driver", "bridge", isolated_network], 30)
                events.append(_process_event("docker-network-create", net_create))
                if net_create.returncode != 0:
                    isolated_network = ""
                    events.append({"step": "network-fallback", "message": "Failed to create internal network, falling back to default."})
            if uses_compose:
                if compose_file is None:
                    return self._failure_results(dynamic_findings, "Detected Compose runtime but compose file was missing.", artifacts, events)
                compose_violations = _compose_safety_violations(compose_file)
                if compose_violations:
                    events.append({
                        "step": "docker-compose-safety",
                        "status": "blocked",
                        "violations": compose_violations,
                    })
                    return self._failure_results(
                        dynamic_findings,
                        "Project Compose execution was blocked by runtime safety policy: " + "; ".join(compose_violations),
                        artifacts,
                        events,
                    )
                stale_compose = _run_process(
                    [docker, "compose", "--project-name", compose_project, "-f", str(compose_file), "down", "--remove-orphans"],
                    60,
                )
                events.append(_process_event("docker-compose-stale-cleanup", stale_compose))
                run = _run_process(
                    [docker, "compose", "--project-name", compose_project, "-f", str(compose_file), "up", "-d", "--build"],
                    self.timeout_seconds,
                )
                events.append(_process_event("docker-compose-up", run))
                if run.returncode != 0:
                    logs_path.write_text("Docker Compose startup failed before probes ran.\n", encoding="utf-8")
                    return self._failure_results(dynamic_findings, "Docker Compose startup failed.", artifacts, events)
                compose_started = True
                mapped_port = _compose_host_port(docker, compose_file, compose_project, container_port)
                if mapped_port is not None:
                    host_port = mapped_port
                    base_url = f"http://127.0.0.1:{host_port}"
                    events.append({"step": "docker-compose-port", "container_port": container_port, "host_port": host_port})
            else:
                build_file = _runtime_dockerfile(profile, dockerfile_path)
                build = _run_process(
                    [docker, "build", "-f", str(build_file), "-t", image_tag, str(profile.root)],
                    self._build_timeout(runtime),
                )
                events.append(_process_event("docker-build", build))
                if build.returncode != 0:
                    logs_path.write_text("Docker build failed before a container was created; no runtime logs were available.\n", encoding="utf-8")
                    return self._failure_results(dynamic_findings, "Docker image build failed.", artifacts, events)
                image_built = True

                tmpfs_size = "512m" if runtime.get("kind") == "go" else "100m"
                run_args = [
                    docker,
                    "run",
                    "-d",
                    "-p",
                    f"{host_port}:{container_port}",
                    "--name",
                    container_name,
                    "--label",
                    "agentaudit.managed=true",
                    "--label",
                    f"agentaudit.project={project_key}",
                    "--label",
                    f"agentaudit.owner-pid={os.getpid()}",
                    "--cap-drop",
                    "ALL",
                    "--security-opt",
                    "no-new-privileges:true",
                    "--memory",
                    "512m",
                    "--cpus",
                    "1.0",
                    "--pids-limit",
                    "100",
                    "--read-only",
                    "--tmpfs",
                    f"/tmp:size={tmpfs_size}",
                    "--stop-timeout",
                    "10",
                ]
                for writable_path in _runtime_writable_paths(runtime):
                    run_args.extend(["--tmpfs", f"{writable_path}:size=128m,mode=0777"])
                if isolated_network:
                    run_args.extend(["--network", isolated_network])
                elif network_mode == "none":
                    run_args.extend(["--network", "none"])
                run_args.append(image_tag)
                run = _run_process(run_args, 60)
                events.append(_process_event("docker-run", run))
                if run.returncode != 0:
                    logs_path.write_text("Docker run failed before a container was created; no runtime logs were available.\n", encoding="utf-8")
                    return self._failure_results(dynamic_findings, "Docker container start failed.", artifacts, events)

                container_created = True

                container_running = _container_is_running(docker, container_name)
                if not container_running:
                    exit_code = _container_exit_code(docker, container_name)
                    logs = _run_process([docker, "logs", container_name], 15)
                    logs_path.write_text((logs.stdout or "") + (logs.stderr or ""), encoding="utf-8", errors="ignore")
                    events.append({"step": "container-exited-early", "exit_code": exit_code, "stdout_tail": (logs.stdout or "")[-500:], "stderr_tail": (logs.stderr or "")[-500:]})
                    return self._failure_results(
                        dynamic_findings,
                        f"Container exited immediately after start (exit code: {exit_code}). Check docker-logs.txt for details.",
                        artifacts, events,
                    )
            startup_wait = self._startup_wait_seconds(runtime)
            ready = _wait_for_port_with_container_check("127.0.0.1", host_port, startup_wait, docker, container_name, uses_compose)
            events.append({"step": "wait-port", "host": "127.0.0.1", "port": host_port, "timeout_seconds": startup_wait, "ready": ready.get("ready", False)})
            if not ready.get("ready"):
                exit_info = ready.get("exit_code")
                exit_msg = f" Container exit code: {exit_info}." if exit_info is not None else ""
                logs = _collect_runtime_logs(docker, container_name, compose_file, compose_project)
                logs_path.write_text((logs.stdout or "") + (logs.stderr or ""), encoding="utf-8", errors="ignore")
                events.append(_process_event("docker-compose-logs" if uses_compose else "docker-logs", logs))
                return self._failure_results(
                    dynamic_findings,
                    f"Service port was not reachable within {startup_wait}s.{exit_msg}",
                    artifacts, events,
                )

            health_result = _wait_for_http_service(base_url, startup_wait)
            health_events = health_result["events"]
            events.extend(health_events)
            events.append(
                {
                    "step": "wait-service-health",
                    "ready": health_result["ready"],
                    "attempts": health_result["attempts"],
                    "timeout_seconds": startup_wait,
                }
            )
            service_healthy = health_result["ready"]

            probe_events = _run_http_probes(profile, dynamic_findings, base_url)
            events.extend(probe_events)
            all_probes_failed = all(e.get("status") == "error" for e in probe_events if e.get("step") == "http-probe")

            # --- exploit execution ---
            exploit_results_by_id: dict[str, Any] = {}
            if not all_probes_failed or service_healthy:
                active_container_id = self._resolve_container_id(
                    docker, container_name, compose_file, compose_project, uses_compose,
                )
                if active_container_id:
                    from agentaudit.exploit import ExploitExecutor
                    exploit_executor = ExploitExecutor(
                        max_findings=self.max_probe_findings,
                        output_dir=runtime_dir / "exploit-pocs",
                    )
                    exploit_results = exploit_executor.execute_exploits(
                        profile=profile,
                        findings=dynamic_findings,
                        base_url=base_url,
                        container_id=active_container_id,
                        docker=docker,
                        output_dir=runtime_dir / "exploit-pocs",
                    )
                    for er in exploit_results:
                        exploit_results_by_id[er.finding_id] = er
                        events.append({
                            "step": "exploit-execute",
                            "finding_id": er.finding_id,
                            "exploit_type": er.exploit_type,
                            "status": er.status,
                            "summary": er.summary[:200],
                        })

            logs = _collect_runtime_logs(docker, container_name, compose_file, compose_project)
            logs_path.write_text((logs.stdout or "") + (logs.stderr or ""), encoding="utf-8", errors="ignore")
            events.append(_process_event("docker-compose-logs" if uses_compose else "docker-logs", logs))
            execution_path.write_text(json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8")

            overall_status = "probes_failed" if all_probes_failed and probe_events else "reachable"
            if all_probes_failed and probe_events and not service_healthy:
                overall_status = "needs_manual_environment"
            overall_summary = (
                f"All HTTP probes failed with connection errors. Service may not be serving on expected endpoints, or may require database/external service dependencies. Base URL: {base_url}"
                if all_probes_failed and probe_events
                else f"Runtime container was built, started, probed, and stopped. Base URL: {base_url}"
            )

            results: list[ValidationResult] = []
            for finding in dynamic_findings:
                exploit_result = exploit_results_by_id.get(finding.finding_id)
                if exploit_result is not None:
                    results.append(self._exploit_result(finding, exploit_result, artifacts, _probe_summaries_for(finding, probe_events)))
                else:
                    results.append(self._result(
                        finding,
                        overall_status,
                        overall_summary,
                        artifacts,
                        _probe_summaries_for(finding, probe_events),
                        [
                            "Probe success means the business entry point is reachable; it is not proof of exploitability by itself.",
                            "Review response differences and application logs before marking the finding confirmed.",
                        ],
                    ))
            return results
        finally:
            if container_created or compose_started:
                final_logs = _collect_runtime_logs(docker, container_name, compose_file, compose_project)
                events.append(_process_event("docker-compose-logs-final" if uses_compose else "docker-logs-final", final_logs))
                existing_log = logs_path.read_text(encoding="utf-8", errors="ignore") if logs_path.exists() else ""
                new_log = (final_logs.stdout or "") + (final_logs.stderr or "")
                if new_log and new_log not in existing_log:
                    logs_path.write_text(existing_log + "\n--- final collection ---\n" + new_log, encoding="utf-8", errors="ignore")
                if uses_compose and compose_file is not None:
                    stop = _run_process(
                        [docker, "compose", "--project-name", compose_project, "-f", str(compose_file), "down", "--remove-orphans"],
                        60,
                    )
                    events.append(_process_event("docker-compose-down", stop))
                else:
                    stop = _run_process([docker, "stop", container_name], 60)
                    events.append(_process_event("docker-stop", stop))
                    rm = _run_process([docker, "rm", "-f", container_name], 30)
                    events.append(_process_event("docker-rm", rm))
            if image_built and not uses_compose:
                image_rm = _run_process([docker, "rmi", "-f", image_tag], 30)
                events.append(_process_event("docker-rmi", image_rm))
            if isolated_network:
                net_rm = _run_process([docker, "network", "rm", isolated_network], 15)
                events.append(_process_event("docker-network-rm", net_rm))
            execution_path.write_text(json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8")
            # Generate cleanup-record.json with real results and post-cleanup verification
            _save_cleanup_record_from_events(
                docker,
                container_name,
                events,
                runtime_dir,
                image_tag=None if uses_compose else image_tag,
            )

    def _failure_results(
        self,
        findings: list[Finding],
        summary: str,
        artifacts: list[str],
        events: list[dict[str, Any]],
    ) -> list[ValidationResult]:
        event_path = next((Path(item) for item in artifacts if item.endswith("runtime-execution.json")), None)
        if event_path:
            event_path.write_text(json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8")
        return [
            self._result(
                finding,
                "failed",
                summary,
                artifacts,
                [],
                ["Runtime execution failed before HTTP probes completed. Check runtime-execution.json and docker-logs.txt."],
            )
            for finding in findings
        ]

    def _result(
        self,
        finding: Finding,
        status: str,
        summary: str,
        artifacts: list[str],
        evidence: list[str],
        limitations: list[str],
    ) -> ValidationResult:
        return ValidationResult(
            finding_id=finding.finding_id,
            validator=self.name,
            status=status,
            validation_type="real_service_docker_probe",
            safety_level="dockerized-harmless-http-probe",
            summary=summary,
            evidence=evidence,
            steps=[
                "Build the generated Docker image for the target project.",
                "Start the container with a local host port mapping.",
                "Wait for the service port to become reachable.",
                "Send harmless HTTP payloads to candidate entry points.",
                "Collect probe output and Docker logs, then stop the container.",
            ],
            artifacts=artifacts,
            payloads=[],
            limitations=limitations,
        )

    def _exploit_result(
        self,
        finding: Finding,
        exploit_result: Any,
        artifacts: list[str],
        probe_evidence: list[str],
    ) -> ValidationResult:
        from agentaudit.models import ExploitResult
        er: ExploitResult = exploit_result
        all_artifacts = artifacts + er.artifacts
        return ValidationResult(
            finding_id=finding.finding_id,
            validator=f"{self.name}+exploit-executor",
            status=er.status,
            validation_type="real_service_target_exploit_poc",
            safety_level=er.safety_level,
            summary=er.summary,
            evidence=probe_evidence + [
                f"Exploit type: {er.exploit_type}",
                f"Baseline status: {er.baseline_request.get('status_code', 'N/A')}",
                f"Attack status: {er.attack_request.get('status_code', 'N/A')}",
                f"Oracle result: {er.assertion_result.get('oracle', 'N/A')} passed={er.assertion_result.get('passed', False)}",
            ],
            steps=[
                "Build and start the target container.",
                "Wait for the service to become healthy.",
                "Send baseline request with normal parameters.",
                "Send attack request with exploit payload.",
                "Run vulnerability-type oracle to judge success.",
                "Collect artifacts and stop the container.",
            ],
            artifacts=all_artifacts,
            payloads=[er.attack_request.get("url", "")],
            limitations=[] if er.status == "verified" else [
                "Exploit did not pass the oracle; vulnerability is not confirmed.",
            ],
        )

    def _resolve_container_id(
        self,
        docker: str,
        container_name: str,
        compose_file: Path | None,
        compose_project: str,
        uses_compose: bool,
    ) -> str:
        if uses_compose and compose_file is not None:
            result = _run_process(
                [docker, "compose", "--project-name", compose_project, "-f", str(compose_file), "ps", "-q"],
                15,
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip().splitlines()[0]
            return ""
        return container_name


def docker_executable() -> str | None:
    found = shutil.which("docker")
    if found:
        return found
    candidates = [
        Path.home() / "AppData" / "Local" / "Programs" / "DockerDesktop" / "resources" / "bin" / "docker.exe",
        Path("C:/Program Files/Docker/Docker/resources/bin/docker.exe"),
    ]
    for candidate in candidates:
        try:
            if candidate.exists():
                return str(candidate)
        except (PermissionError, OSError):
            continue
    return None


def _runtime_dockerfile(profile: RepositoryProfile, generated_dockerfile: Path) -> Path:
    """Use a target's Dockerfile when present; otherwise use AgentAudit's generated one."""
    runtime = profile.runtime or {}
    if runtime.get("kind") == "dockerfile":
        configured = str(runtime.get("dockerfile") or "Dockerfile")
        candidate = profile.root / configured
        if candidate.is_file():
            return candidate
    return generated_dockerfile


def _runtime_compose_file(profile: RepositoryProfile) -> Path | None:
    runtime = profile.runtime or {}
    configured = str(runtime.get("compose_file") or "")
    if not configured:
        return None
    candidate = profile.root / configured
    return candidate if candidate.is_file() else None


def _runtime_writable_paths(runtime: dict[str, Any]) -> list[str]:
    paths: list[str] = []
    for value in runtime.get("writable_paths") or []:
        path = str(value).replace("\\", "/").rstrip("/")
        if not path.startswith("/app/"):
            continue
        if ".." in Path(path).parts:
            continue
        if path not in paths:
            paths.append(path)
    return paths[:8]


def _compose_safety_violations(compose_file: Path) -> list[str]:
    """Reject target Compose features that could escape the audit boundary."""
    try:
        document = yaml.safe_load(compose_file.read_text(encoding="utf-8", errors="replace")) or {}
    except (OSError, yaml.YAMLError) as exc:
        return [f"Compose file could not be parsed safely: {exc}"]
    services = document.get("services") if isinstance(document, dict) else None
    if not isinstance(services, dict) or not services:
        return ["Compose file has no services mapping"]

    violations: list[str] = []
    for service_name, raw_service in services.items():
        if not isinstance(raw_service, dict):
            continue
        prefix = f"service {service_name}"
        if raw_service.get("privileged") is True:
            violations.append(f"{prefix} requests privileged mode")
        if str(raw_service.get("network_mode", "")).lower() == "host":
            violations.append(f"{prefix} requests host networking")
        if str(raw_service.get("pid", "")).lower() == "host" or str(raw_service.get("ipc", "")).lower() == "host":
            violations.append(f"{prefix} joins a host namespace")
        if raw_service.get("devices"):
            violations.append(f"{prefix} maps host devices")
        cap_add = raw_service.get("cap_add") or []
        if isinstance(cap_add, str):
            cap_add = [cap_add]
        dangerous_caps = {str(item).upper() for item in cap_add} & {"ALL", "SYS_ADMIN", "SYS_PTRACE", "NET_ADMIN"}
        if dangerous_caps:
            violations.append(f"{prefix} adds dangerous capabilities: {', '.join(sorted(dangerous_caps))}")
        security_opt = raw_service.get("security_opt") or []
        if isinstance(security_opt, str):
            security_opt = [security_opt]
        if any("unconfined" in str(item).lower() for item in security_opt):
            violations.append(f"{prefix} disables a container security profile")
        for volume in raw_service.get("volumes") or []:
            source = ""
            target = ""
            if isinstance(volume, str):
                parts = volume.split(":")
                if len(parts) >= 2:
                    source, target = parts[0], parts[1]
            elif isinstance(volume, dict) and str(volume.get("type", "")).lower() == "bind":
                source, target = str(volume.get("source", "")), str(volume.get("target", ""))
            normalized = source.replace("\\", "/").lower().rstrip("/")
            target_normalized = target.replace("\\", "/").lower()
            if "docker.sock" in normalized or "docker.sock" in target_normalized:
                violations.append(f"{prefix} mounts the Docker socket")
            if normalized in {"/", "/etc", "/proc", "/sys", "/var/run", "c:"}:
                violations.append(f"{prefix} bind-mounts sensitive host path {source}")
    return sorted(set(violations))


def _compose_host_port(
    docker: str,
    compose_file: Path,
    compose_project: str,
    container_port: int,
) -> int | None:
    try:
        document = yaml.safe_load(compose_file.read_text(encoding="utf-8", errors="replace")) or {}
    except (OSError, yaml.YAMLError):
        return None
    services = document.get("services") if isinstance(document, dict) else None
    if not isinstance(services, dict):
        return None
    for service_name in services:
        completed = _run_process(
            [
                docker,
                "compose",
                "--project-name",
                compose_project,
                "-f",
                str(compose_file),
                "port",
                str(service_name),
                str(container_port),
            ],
            15,
        )
        if completed.returncode != 0:
            continue
        match = re.search(r":(?P<port>\d+)\s*$", completed.stdout.strip())
        if match:
            return int(match.group("port"))
    return None


def _collect_runtime_logs(
    docker: str,
    container_name: str,
    compose_file: Path | None,
    compose_project: str,
) -> subprocess.CompletedProcess[str]:
    if compose_file is not None:
        return _run_process(
            [docker, "compose", "--project-name", compose_project, "-f", str(compose_file), "logs", "--no-color"],
            30,
        )
    return _run_process([docker, "logs", container_name], 30)


def _run_http_probes(profile: RepositoryProfile, findings: list[Finding], base_url: str) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for finding in findings:
        endpoints = _candidate_probe_targets_for_finding(profile, finding)[:8]
        for method, endpoint in endpoints:
            payloads = _payloads_for_finding(finding) if method == "GET" else [""]
            for payload in payloads:
                url = base_url.rstrip("/") + endpoint + payload
                started = time.perf_counter()
                try:
                    request = urllib.request.Request(url, method=method)
                    with urllib.request.urlopen(request, timeout=8) as response:
                        body = response.read(700).decode("utf-8", errors="replace")
                        events.append(
                            {
                                "step": "http-probe",
                                "finding_id": finding.finding_id,
                                "url": url,
                                "method": method,
                                "status": response.status,
                                "duration_ms": int((time.perf_counter() - started) * 1000),
                                "body_preview": body.replace("\n", " ")[:300],
                            }
                        )
                except urllib.error.HTTPError as exc:
                    events.append(
                        {
                            "step": "http-probe",
                            "finding_id": finding.finding_id,
                            "url": url,
                            "method": method,
                            "status": exc.code,
                            "duration_ms": int((time.perf_counter() - started) * 1000),
                            "body_preview": "",
                        }
                    )
                except OSError as exc:
                    events.append(
                        {
                            "step": "http-probe",
                            "finding_id": finding.finding_id,
                            "url": url,
                            "method": method,
                            "status": "error",
                            "duration_ms": int((time.perf_counter() - started) * 1000),
                            "error": str(exc),
                        }
                    )
    return events


def _probe_summaries_for(finding: Finding, events: list[dict[str, Any]]) -> list[str]:
    summaries = []
    for event in events:
        if event.get("step") != "http-probe" or event.get("finding_id") != finding.finding_id:
            continue
        summaries.append(f"{event.get('status')} {event.get('url')}")
    return summaries[:12]


def _profile(**values: Any) -> dict[str, Any]:
    values.setdefault("evidence", [])
    values["docker_available"] = bool(docker_executable())
    values["docker_executable"] = docker_executable() or ""
    return values


def _detect_node_runtime(root: Path, package_json: Path, frameworks: list[str]) -> dict[str, Any] | None:
    try:
        package = json.loads(package_json.read_text(encoding="utf-8", errors="ignore"))
    except json.JSONDecodeError:
        return None
    scripts = package.get("scripts") if isinstance(package, dict) else {}
    if not isinstance(scripts, dict):
        scripts = {}
    script_name = "start" if "start" in scripts else "dev" if "dev" in scripts else ""
    if not script_name:
        return None
    return _profile(
        kind="node",
        framework="Express" if "Express" in frameworks else "Node.js",
        start_command=f"npm run {script_name}",
        port=_guess_port(root, 3000),
        confidence="High",
        evidence=[f"package.json scripts.{script_name}: {scripts[script_name]}"],
    )


def _parse_go_version(root: Path) -> str:
    """Extract the declared Go toolchain version from go.mod."""
    go_mod = root / "go.mod"
    if go_mod.exists():
        m = re.search(r"^go\s+(\d+\.\d+(?:\.\d+)?)", go_mod.read_text(errors="ignore"), re.MULTILINE)
        if m:
            return m.group(1)
    return "1.22"


def _go_image_version(toolchain_version: str) -> str:
    """Official golang images use a major.minor tag even when go.mod has a patch."""
    match = re.match(r"(\d+\.\d+)", toolchain_version)
    return match.group(1) if match else "1.22"


def _resolve_go_image(tag_version: str) -> str:
    """Return a golang image tag that exists locally, falling back from the
    requested version to the best available local golang image."""
    requested = f"golang:{tag_version}-alpine"
    try:
        result = subprocess.run(
            ["docker", "images", "-q", requested],
            capture_output=True, text=True, timeout=10,
        )
        if result.stdout.strip():
            return requested
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        pass
    try:
        result = subprocess.run(
            ["docker", "images", "--format", "{{.Repository}}:{{.Tag}}", "golang"],
            capture_output=True, text=True, timeout=10,
        )
        local_tags = [line.strip() for line in result.stdout.strip().splitlines() if line.strip()]
        alpine_tags = [t for t in local_tags if "alpine" in t]
        non_alpine_tags = [t for t in local_tags if "alpine" not in t and t != "golang:<none>"]
        for pool in [alpine_tags, non_alpine_tags]:
            versioned = []
            for t in pool:
                vm = re.search(r"golang:(\d+\.\d+)", t)
                if vm:
                    versioned.append((vm.group(1), t))
            if versioned:
                versioned.sort(key=lambda x: tuple(int(p) for p in x[0].split(".")), reverse=True)
                return versioned[0][1]
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        pass
    return requested


def _detect_go_runtime(root: Path) -> dict[str, Any] | None:
    """Detect conventional Go web-service entry points without guessing for libraries."""
    if not (root / "go.mod").exists():
        return None
    has_root_main = (root / "main.go").exists()
    cmd_entries = sorted(p.parent.name for p in (root / "cmd").glob("*/main.go")) if (root / "cmd").is_dir() else []
    has_cmd_main = bool(cmd_entries)
    if not has_root_main and not has_cmd_main:
        return None
    project_name = root.name.lower()
    is_git_service = project_name.startswith(("gogs", "gitea"))
    service_name = "gogs" if project_name.startswith("gogs") else "gitea" if project_name.startswith("gitea") else ""
    go_entry = "."
    if is_git_service:
        preferred_entry = "gogs" if project_name.startswith("gogs") else "gitea"
        if preferred_entry in cmd_entries:
            go_entry = f"./cmd/{preferred_entry}"
        elif cmd_entries and not has_root_main:
            go_entry = f"./cmd/{cmd_entries[0]}"
    elif not has_root_main and len(cmd_entries) == 1:
        go_entry = f"./cmd/{cmd_entries[0]}"
    elif not has_root_main:
        return None
    start_command = f"go run {go_entry} web" if is_git_service else f"go run {go_entry}"
    default_port = 3000 if is_git_service else 8080
    evidence = ["Found go.mod"]
    if has_root_main:
        evidence.append("Found main.go in project root.")
    if has_cmd_main:
        evidence.append(f"Found cmd/ entry points: {', '.join(cmd_entries)}")
    evidence.append(f"Selected Go entry point: {go_entry}")
    evidence.append(f"Detected {'Gogs/Gitea' if is_git_service else 'Go'} startup command: {start_command}")
    if service_name == "gogs":
        evidence.append("Gogs runtime adapter will create an ephemeral SQLite configuration under /tmp.")
    return _profile(
        kind="go",
        framework="Gogs/Gitea" if is_git_service else "Go",
        start_command=start_command,
        port=_guess_port(root, default_port),
        confidence="High",
        evidence=evidence,
        go_entry=go_entry,
        service_name=service_name,
        runtime_adapter="gogs-ephemeral-sqlite" if service_name == "gogs" else "",
    )


def _find_fastapi_app(source_files: list[SourceFile]) -> dict[str, Any] | None:
    for source_file in source_files:
        if source_file.language != "Python":
            continue
        text = _safe_read(source_file.path)
        match = re.search(r"(?P<var>[A-Za-z_][\w]*)\s*=\s*FastAPI\s*\(", text)
        if match:
            return {"file": source_file.relative_path, "module": _module_name(source_file.relative_path), "variable": match.group("var")}
    return None


def _find_flask_factory(text: str) -> str | None:
    priority_names = ["create_app", "make_app", "build_app"]
    factory_pattern = re.compile(
        r"^\s*def\s+(?P<name>(?:create|make|build)[A-Za-z_][\w]*)\s*\((?P<params>[^)]*)\)\s*(?:->[^:]+)?\s*:",
        flags=re.MULTILINE,
    )
    matches = list(factory_pattern.finditer(text))
    if not matches:
        return None
    for name in priority_names:
        for m in matches:
            if m.group("name") == name and _factory_body_contains_flask(text, m):
                return name
    for m in matches:
        if _factory_body_contains_flask(text, m):
            return m.group("name")
    return None


def _factory_body_contains_flask(text: str, match: re.Match) -> bool:
    body_start = match.end()
    indent = len(match.group(0)) - len(match.group(0).lstrip())
    lines = text[body_start:].split("\n")
    body_lines = []
    for line in lines:
        if not line.strip():
            body_lines.append(line)
            continue
        current_indent = len(line) - len(line.lstrip())
        if current_indent <= indent and body_lines:
            break
        body_lines.append(line)
    body = "\n".join(body_lines)
    return bool(re.search(r"\bFlask\s*\(", body))


def _find_flask_app(source_files: list[SourceFile], entry_points: list[dict[str, Any]]) -> dict[str, Any] | None:
    route_counts: dict[str, int] = {}
    for entry in entry_points:
        if str(entry.get("type")) == "Flask route":
            route_counts[str(entry.get("file"))] = route_counts.get(str(entry.get("file")), 0) + 1
    for source_file in source_files:
        if source_file.language != "Python":
            continue
        text = _safe_read(source_file.path)
        has_flask_import = re.search(
            r"^\s*(?:from\s+flask\s+import|import\s+flask\b)",
            text,
            flags=re.MULTILINE,
        )
        has_flask_instance = re.search(
            r"^[A-Za-z_]\w*\s*=\s*Flask\s*\(",
            text,
            flags=re.MULTILINE,
        )
        # Flask's documented application-factory convention constructs the app inside
        # a callable such as ``create_app`` instead of exposing a module-level app.
        # Priority: create_app > make_app > build_app, then any create/make/build prefix.
        # The factory body (not the whole file) must contain Flask() to qualify.
        factory_name = _find_flask_factory(text)
        has_app_signal = has_flask_instance or factory_name or route_counts.get(source_file.relative_path)
        if has_app_signal or (has_flask_import and has_flask_instance):
            result = {
                "file": source_file.relative_path,
                "module": _module_name(source_file.relative_path),
                "route_count": route_counts.get(source_file.relative_path, 0),
            }
            if factory_name:
                result["factory"] = factory_name
            return result
    return None


def _candidate_endpoints(profile: RepositoryProfile) -> list[str]:
    endpoints = ["/"]
    for entry in profile.entry_points:
        route = _extract_route(str(entry.get("signature", "")))
        if route and route not in endpoints:
            endpoints.append(route)
    return endpoints[:20]


def _candidate_endpoints_for_finding(profile: RepositoryProfile, finding: Finding) -> list[str]:
    """Prefer routes declared in the vulnerable file, then retain global fallbacks."""
    local_routes: list[str] = []
    for entry in profile.entry_points:
        if str(entry.get("file", "")) != finding.file_path:
            continue
        route = _extract_route(str(entry.get("signature", "")))
        if route and route not in local_routes:
            local_routes.append(route)
    fallback_routes = [route for route in _candidate_endpoints(profile) if route not in local_routes]
    return (local_routes + fallback_routes)[:20]


def _candidate_probe_targets_for_finding(
    profile: RepositoryProfile,
    finding: Finding,
) -> list[tuple[str, str]]:
    """Return method-aware routes, using OPTIONS for potentially mutating endpoints."""
    targets: list[tuple[str, str]] = []
    entries = [
        entry for entry in profile.entry_points
        if str(entry.get("file", "")) == finding.file_path
    ]
    entries.extend(
        entry for entry in profile.entry_points
        if str(entry.get("file", "")) != finding.file_path
    )
    for entry in entries:
        path = _extract_route(str(entry.get("signature", "")))
        if not path:
            continue
        target = (_entry_probe_method(entry), path)
        if target not in targets:
            targets.append(target)
    for path in _candidate_endpoints_for_finding(profile, finding):
        target = ("GET", path)
        if target not in targets:
            targets.append(target)
    return targets[:20] or [("GET", "/")]


def _entry_probe_method(entry: dict[str, Any]) -> str:
    signature = str(entry.get("signature", "")).lower()
    entry_type = str(entry.get("type", "")).lower()
    mutating_markers = (".post(", ".put(", ".patch(", ".delete(", "postmapping", "putmapping", "patchmapping", "deletemapping")
    if any(marker in signature for marker in mutating_markers):
        return "OPTIONS"
    if "flask route" in entry_type and re.search(r"methods\s*=\s*\[[^\]]*['\"](?:post|put|patch|delete)['\"]", signature):
        return "OPTIONS"
    return "GET"


def _payloads_for_finding(finding: Finding) -> list[str]:
    category = finding.category.lower()
    if "sql" in category:
        return ["?q=agentaudit", "?q=agentaudit%27%20OR%20%271%27%3D%271"]
    if "command" in category:
        return ["?host=127.0.0.1", "?host=127.0.0.1%20%26%26%20echo%20agentaudit_safe"]
    if "path traversal" in category or "file" in category:
        return ["?file=readme.txt", "?file=..%2Fsecret.txt"]
    if "unsafe evaluation" in category:
        return ["?expr=1%2B1", "?expr=__import__%28%27math%27%29.sqrt%284%29"]
    return []


def _extract_route(signature: str) -> str:
    match = re.search(r"['\"](?P<route>/[^'\"]*)['\"]", signature)
    if not match:
        return ""
    route = match.group("route")
    return route if route.startswith("/") else f"/{route}"


def _render_dockerfile(profile: RepositoryProfile) -> str:
    runtime = profile.runtime
    kind = runtime.get("kind")
    start = runtime.get("start_command") or "python --version"
    if kind == "node":
        copy_lock = "COPY package-lock.json /app/\n" if (profile.root / "package-lock.json").exists() else ""
        install = "RUN npm ci --production 2>/dev/null || npm install --production\n" if (profile.root / "package.json").exists() else ""
        return f"""FROM node:20-slim
WORKDIR /app
COPY package.json /app/
{copy_lock}{install}COPY . /app
EXPOSE {runtime.get('port') or 3000}
CMD {json.dumps(_split_command(start))}
"""
    if kind == "php":
        composer_install = ""
        if (profile.root / "composer.json").exists() and not (profile.root / "vendor").is_dir():
            copy_lock = "COPY composer.lock /app/\n" if (profile.root / "composer.lock").exists() else ""
            composer_install = f"{copy_lock}RUN apt-get update && apt-get install -y unzip curl && curl -sS https://getcomposer.org/installer | php -- --install-dir=/usr/local/bin --filename=composer && composer install --no-dev --no-interaction 2>/dev/null || true\n"
        return f"""FROM php:8.3-cli
WORKDIR /app
COPY composer.json /app/
{composer_install}COPY . /app
EXPOSE {runtime.get('port') or 8000}
CMD {json.dumps(_split_command(start))}
"""
    if kind == "go":
        go_module_copy = "COPY go.mod /app/\n"
        if (profile.root / "go.sum").exists():
            go_module_copy += "COPY go.sum /app/\n"
        go_version = _parse_go_version(profile.root)
        go_image = _resolve_go_image(_go_image_version(go_version))
        requested_toolchain = f"go{go_version}+auto" if go_version.count(".") == 2 else "auto"
        go_entry = str(runtime.get("go_entry") or ".")
        start_parts = _split_command(start)
        runtime_args = start_parts[3:] if start_parts[:2] == ["go", "run"] and len(start_parts) >= 3 else []
        binary_path = "/usr/local/bin/agentaudit-target"
        runtime_command = [binary_path, *runtime_args]
        gogs_bootstrap = ""
        if runtime.get("service_name") == "gogs":
            config_path = "/tmp/agentaudit-gogs/custom/conf/app.ini"
            gogs_bootstrap = f"""RUN mkdir -p /usr/local/share/agentaudit && printf '%s\\n' 'RUN_USER = root' '' '[database]' 'TYPE = sqlite3' 'PATH = /tmp/agentaudit-gogs/data/gogs.db' '' '[repository]' 'ROOT = /tmp/agentaudit-gogs/repositories' '' '[repository.upload]' 'TEMP_PATH = /tmp/agentaudit-gogs/uploads' '' '[server]' 'APP_DATA_PATH = /tmp/agentaudit-gogs/data' 'HTTP_ADDR = 0.0.0.0' 'HTTP_PORT = {runtime.get('port') or 3000}' 'DISABLE_SSH = true' '' '[attachment]' 'PATH = /tmp/agentaudit-gogs/attachments' '' '[picture]' 'AVATAR_UPLOAD_PATH = /tmp/agentaudit-gogs/avatars' 'REPOSITORY_AVATAR_UPLOAD_PATH = /tmp/agentaudit-gogs/repo-avatars' '' '[log]' 'ROOT_PATH = /tmp/agentaudit-gogs/log' 'MODE = console' > /usr/local/share/agentaudit/gogs-app.ini
RUN printf '%s\\n' '#!/bin/sh' 'set -eu' 'mkdir -p /tmp/agentaudit-gogs/custom/conf /tmp/agentaudit-gogs/data /tmp/agentaudit-gogs/repositories /tmp/agentaudit-gogs/log /tmp/agentaudit-gogs/uploads /tmp/agentaudit-gogs/attachments /tmp/agentaudit-gogs/avatars /tmp/agentaudit-gogs/repo-avatars /tmp/agentaudit-gogs/home' 'cp /usr/local/share/agentaudit/gogs-app.ini {config_path}' 'secret_key="$(cat /proc/sys/kernel/random/uuid)$(cat /proc/sys/kernel/random/uuid)"' 'printf "\\n[security]\\nSECRET_KEY = %s\\n" "$secret_key" >> {config_path}' 'export HOME=/tmp/agentaudit-gogs/home' 'export GOGS_WORK_DIR=/tmp/agentaudit-gogs' 'exec {binary_path} web --config {config_path}' > /usr/local/bin/agentaudit-gogs-entrypoint && chmod 755 /usr/local/bin/agentaudit-gogs-entrypoint
"""
            runtime_command = ["/usr/local/bin/agentaudit-gogs-entrypoint"]
        is_alpine = "alpine" in go_image
        # Official golang Debian images already include git and gcc.
        # Alpine images need explicit package install; skip apt-get to
        # avoid depending on external package mirrors at build time.
        pkg_install = "RUN apk add --no-cache git gcc musl-dev\n" if is_alpine else ""
        return f"""FROM {go_image}
WORKDIR /app
ENV GOPATH=/opt/agentaudit-go GOMODCACHE=/opt/agentaudit-go/pkg/mod GOCACHE=/tmp/go-build GOTMPDIR=/tmp GOTOOLCHAIN={requested_toolchain} GOROOT_BOOTSTRAP=/usr/local/go
RUN mkdir -p /tmp/go-build /opt/agentaudit-go/pkg/mod /opt/agentaudit-go/pkg/sumdb && chmod 777 /tmp/go-build
{pkg_install}{go_module_copy}RUN go version && go mod download
RUN chmod -R a+rX /opt/agentaudit-go
COPY . /app
RUN go build -o {binary_path} {go_entry}
{gogs_bootstrap}EXPOSE {runtime.get('port') or 8080}
CMD {json.dumps(runtime_command)}
"""
    pip_install = ""
    copy_first = ""
    if (profile.root / "requirements.txt").exists():
        copy_first = "COPY requirements.txt /app/\n"
        pip_install = "RUN pip install --no-cache-dir -r requirements.txt\n"
    elif (profile.root / "pyproject.toml").exists():
        pip_install = (
            "RUN pip install --no-cache-dir build hatchling flit_core 2>/dev/null || true\n"
            "RUN pip install --no-cache-dir . 2>/dev/null || pip install --no-cache-dir -e . 2>/dev/null || true\n"
        )
    elif (profile.root / "setup.py").exists() or (profile.root / "setup.cfg").exists():
        pip_install = "RUN pip install --no-cache-dir . 2>/dev/null || true\n"
    return f"""FROM python:3.12-slim
WORKDIR /app
{copy_first}COPY . /app
{pip_install}EXPOSE {runtime.get('port') or 8000}
CMD {json.dumps(_split_command(start))}
"""


def _render_compose(profile: RepositoryProfile, runtime_dir: Path) -> str:
    port = profile.runtime.get("port") or DEFAULT_PORT
    return f"""services:
  target:
    build:
      context: {profile.root.as_posix()}
      dockerfile: {runtime_dir.joinpath('Dockerfile.agentaudit').as_posix()}
    ports:
      - "{port}:{port}"
    read_only: true
    tmpfs:
      - "/tmp:size=100m"
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    mem_limit: 512m
    cpus: 1.0
    pids_limit: 100
    stop_grace_period: 10s
networks:
  audit_internal:
    internal: true
"""


def _render_run_script(profile: RepositoryProfile) -> str:
    port = profile.runtime.get("port") or DEFAULT_PORT
    docker = docker_executable() or "docker"
    return f"""$ErrorActionPreference = "Stop"
$docker = "{docker}"
$image = "agentaudit-target"
& $docker build -f "$PSScriptRoot\\Dockerfile.agentaudit" -t $image "{profile.root}"
& $docker run --rm -p {port}:{port} --name agentaudit-target-runtime $image
"""


def _render_probe_script() -> str:
    return """from __future__ import annotations

import argparse
import urllib.error
import urllib.request


def fetch(url: str) -> None:
    try:
        with urllib.request.urlopen(url, timeout=8) as response:
            body = response.read(800).decode("utf-8", errors="replace")
            print(f"{response.status} {url}")
            print(body.replace("\\n", " ")[:300])
    except urllib.error.HTTPError as exc:
        print(f"{exc.code} {url}")
    except OSError as exc:
        print(f"ERROR {url}: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("paths", nargs="*", default=["/"])
    args = parser.parse_args()
    for path in args.paths:
        fetch(args.base_url.rstrip("/") + "/" + path.lstrip("/"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
"""


def _run_process(command: list[str], timeout_seconds: int) -> subprocess.CompletedProcess[str]:
    return run_managed_process(command, timeout_seconds)


@contextmanager
def _project_runtime_lock(root: Path, timeout_seconds: float = 5.0) -> Iterator[None]:
    """Serialize runtime sessions for one target across threads and processes."""
    key = hashlib.sha1(str(root.resolve()).encode("utf-8")).hexdigest()[:16]
    with _RUNTIME_THREAD_LOCKS_GUARD:
        thread_lock = _RUNTIME_THREAD_LOCKS.setdefault(key, threading.Lock())
    if not thread_lock.acquire(timeout=timeout_seconds):
        raise RuntimeBusyError(
            f"Another AgentAudit runtime session is already active for {root}. "
            "Wait for it to finish or stop that scan before retrying."
        )

    handle = None
    acquired = False
    try:
        lock_dir = Path(tempfile.gettempdir()) / "agentaudit-runtime-locks"
        lock_dir.mkdir(parents=True, exist_ok=True)
        lock_path = lock_dir / f"{key}.lock"
        handle = lock_path.open("a+b")
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"0")
            handle.flush()
        deadline = time.monotonic() + timeout_seconds
        while time.monotonic() < deadline:
            try:
                handle.seek(0)
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                acquired = True
                break
            except (BlockingIOError, OSError):
                time.sleep(0.1)
        if not acquired:
            raise RuntimeBusyError(
                f"Another AgentAudit process is already validating {root}. "
                "Duplicate Docker startup was blocked."
            )
        yield
    finally:
        if acquired and handle is not None:
            try:
                handle.seek(0)
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass
        if handle is not None:
            handle.close()
        thread_lock.release()


def _cleanup_managed_runtime_containers(
    docker: str,
    project_key: str,
    events: list[dict[str, Any]],
) -> None:
    """Remove only stale containers explicitly labelled as AgentAudit-owned."""
    listed = _run_process(
        [
            docker,
            "ps",
            "-aq",
            "--filter",
            "label=agentaudit.managed=true",
            "--filter",
            f"label=agentaudit.project={project_key}",
        ],
        15,
    )
    events.append(_process_event("docker-stale-list", listed))
    if listed.returncode != 0:
        return
    stale_ids = [line.strip() for line in listed.stdout.splitlines() if line.strip()]
    for container_id in stale_ids:
        removed = _run_process([docker, "rm", "-f", container_id], 30)
        events.append(_process_event("docker-stale-rm", removed))


def _process_event(step: str, completed: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    return {
        "step": step,
        "returncode": completed.returncode,
        "stdout_tail": (completed.stdout or "")[-2000:],
        "stderr_tail": (completed.stderr or "")[-2000:],
    }


def _wait_for_port(host: str, port: int, timeout_seconds: int) -> bool:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=2):
                return True
        except OSError:
            time.sleep(1)
    return False


def _wait_for_port_with_container_check(host: str, port: int, timeout_seconds: int, docker: str, container_name: str, uses_compose: bool) -> dict[str, Any]:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=2):
                return {"ready": True}
        except OSError:
            if not uses_compose and not _container_is_running(docker, container_name):
                return {"ready": False, "exit_code": _container_exit_code(docker, container_name)}
            time.sleep(1)
    if not uses_compose:
        return {"ready": False, "exit_code": _container_exit_code(docker, container_name) if not _container_is_running(docker, container_name) else None}
    return {"ready": False}


def _container_is_running(docker: str, container_name: str) -> bool:
    result = _run_process([docker, "inspect", "--format", "{{.State.Running}}", container_name], 10)
    if result.returncode != 0:
        return False
    return result.stdout.strip().lower() == "true"


def _container_exit_code(docker: str, container_name: str) -> int | None:
    result = _run_process([docker, "inspect", "--format", "{{.State.ExitCode}}", container_name], 10)
    if result.returncode != 0:
        return None
    try:
        return int(result.stdout.strip())
    except (ValueError, TypeError):
        return None


def _select_host_port(preferred: int) -> int:
    if _port_available(preferred):
        return preferred
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _port_available(port: int) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", port))
            return True
    except OSError:
        return False


def _image_tag(root: Path) -> str:
    digest = hashlib.sha1(str(root.resolve()).encode("utf-8")).hexdigest()[:10]
    return f"agentaudit-target-{digest}"


def _first_existing(root: Path, names: list[str]) -> Path | None:
    for name in names:
        candidate = root / name
        if candidate.exists():
            return candidate
    return None


def _framework(frameworks: list[str]) -> str:
    return frameworks[0] if frameworks else ""


def _guess_port(root: Path, default: int) -> int:
    # Check Dockerfile EXPOSE first (highest priority for dockerfile-based projects)
    for dockerfile_name in ["Dockerfile", "dockerfile"]:
        dockerfile_path = root / dockerfile_name
        text = _safe_read(dockerfile_path)
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("EXPOSE"):
                try:
                    port = int(stripped.split()[1])
                    if 1 <= port <= 65535:
                        return port
                except (IndexError, ValueError):
                    pass
    patterns = [
        re.compile(r"PORT\s*=\s*(?P<port>\d{2,5})"),
        re.compile(r"port\s*[:=]\s*(?P<port>\d{2,5})", re.IGNORECASE),
        re.compile(r":(?P<port>\d{4,5})"),
    ]
    for path in [root / ".env", root / "docker-compose.yml", root / "docker-compose.yaml", root / "package.json"]:
        text = _safe_read(path)
        for pattern in patterns:
            match = pattern.search(text)
            if match:
                port = int(match.group("port"))
                if 1 <= port <= 65535:
                    return port
    return default


def _module_name(relative_path: str) -> str:
    path = Path(relative_path)
    without_suffix = path.with_suffix("")
    return ".".join(part for part in without_suffix.parts if part != "__init__")


def _split_command(command: str) -> list[str]:
    return command.split()


def _safe_read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _run_health_check(base_url: str) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for path in ["/", "/health", "/healthz", "/ping", "/api/health"]:
        url = base_url.rstrip("/") + path
        started = time.perf_counter()
        try:
            request = urllib.request.Request(url, method="GET")
            with urllib.request.urlopen(request, timeout=5) as response:
                events.append({
                    "step": "health-check",
                    "url": url,
                    "status": response.status,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                })
                return events
        except urllib.error.HTTPError as exc:
            events.append({
                "step": "health-check",
                "url": url,
                "status": exc.code,
                "duration_ms": int((time.perf_counter() - started) * 1000),
            })
            if exc.code in (200, 301, 302, 401, 403):
                return events
        except OSError:
            events.append({
                "step": "health-check",
                "url": url,
                "status": "error",
                "duration_ms": int((time.perf_counter() - started) * 1000),
            })
    return events


def _wait_for_http_service(base_url: str, timeout_seconds: int) -> dict[str, Any]:
    """Wait for an HTTP response, not merely Docker's published TCP proxy."""
    deadline = time.time() + timeout_seconds
    attempts = 0
    last_events: list[dict[str, Any]] = []
    while True:
        attempts += 1
        last_events = _run_health_check(base_url)
        if any(_is_http_response(event.get("status")) for event in last_events):
            return {"ready": True, "attempts": attempts, "events": last_events}
        if time.time() >= deadline:
            return {"ready": False, "attempts": attempts, "events": last_events}
        time.sleep(2)


def _is_http_response(status: Any) -> bool:
    return isinstance(status, int) and 100 <= status <= 599


def _save_cleanup_record_from_events(
    docker: str,
    container_name: str,
    events: list[dict[str, Any]],
    runtime_dir: Path,
    image_tag: str | None = None,
) -> None:
    """Generate cleanup-record.json from actual cleanup events with post-cleanup verification."""
    from datetime import datetime, timezone

    cleanup_events = [
        e for e in events
        if e.get("step", "") in ("docker-stop", "docker-rm", "docker-rmi", "docker-compose-down")
    ]
    if not cleanup_events:
        return

    cleanup_commands: list[dict[str, Any]] = []
    for ev in cleanup_events:
        step = ev.get("step", "")
        if step == "docker-compose-down":
            command = f"docker compose down {container_name}"
        elif step == "docker-rmi":
            command = f"docker rmi -f {image_tag}"
        elif step == "docker-rm":
            command = f"docker rm -f {container_name}"
        else:
            command = f"docker stop {container_name}"
        cleanup_commands.append({
            "command": command,
            "returncode": ev.get("returncode", -1),
            "stdout_tail": ev.get("stdout_tail", "")[-2000:],
            "stderr_tail": ev.get("stderr_tail", "")[-2000:],
        })

    post_cleanup: dict[str, Any] = {}
    try:
        inspect_result = _run_process([docker, "inspect", container_name], 10)
        post_cleanup["docker_inspect_container"] = {
            "returncode": inspect_result.returncode,
            "output_tail": (inspect_result.stdout or "")[-500:],
        }
        post_cleanup["container_absent"] = inspect_result.returncode != 0
    except Exception:
        post_cleanup["container_absent"] = None

    if image_tag:
        try:
            inspect_image = _run_process([docker, "image", "inspect", image_tag], 10)
            post_cleanup["docker_inspect_image"] = {
                "returncode": inspect_image.returncode,
                "output_tail": (inspect_image.stdout or "")[-500:],
            }
            post_cleanup["image_absent"] = inspect_image.returncode != 0
        except Exception:
            post_cleanup["image_absent"] = None
    else:
        post_cleanup["image_absent"] = True

    cleanup_success = (
        all(cmd.get("returncode") == 0 for cmd in cleanup_commands)
        and post_cleanup.get("container_absent") is True
        and post_cleanup.get("image_absent") is True
    )

    record = {
        "container_id": container_name,
        "image_tag": image_tag,
        "cleanup_commands": cleanup_commands,
        "post_cleanup_verification": post_cleanup,
        "cleanup_success": cleanup_success,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }

    record_path = runtime_dir / "cleanup-record.json"
    record_path.write_text(
        json.dumps(record, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
