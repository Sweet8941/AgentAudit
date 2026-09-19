from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import sys
from pathlib import Path
from typing import Any

from agentaudit.models import Finding, RepositoryProfile, ScannerResult
from agentaudit.process import run_managed_process


class SemgrepScanner:
    name = "semgrep"

    def __init__(self, executable: str = "semgrep", timeout_seconds: int = 600) -> None:
        self.executable = executable
        self.timeout_seconds = _env_int("AGENTAUDIT_SEMGREP_TIMEOUT_SECONDS", timeout_seconds)

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="Semgrep is not installed or not on PATH.",
                findings=[],
            )

        arguments = [
            "scan",
            "--config",
            "auto",
            "--json",
            "--quiet",
            str(profile.root),
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            env = os.environ.copy()
            env.setdefault("SEMGREP_LOG_FILE", str(Path(temp_dir) / "semgrep.log"))
            command = _semgrep_command(executable, arguments, env)
            completed = _run_command(command, self.timeout_seconds, env=env)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="failed",
                message=_format_process_failure("Semgrep produced no JSON output.", completed),
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name,
                status="failed",
                message=f"Could not parse Semgrep JSON output: {exc}",
                findings=[],
            )

        findings = parse_semgrep_report(report, profile.root)
        status = "completed" if completed.returncode == 0 else "failed"
        message = f"Semgrep completed with {len(findings)} finding(s)."
        if completed.returncode != 0:
            message = _format_process_failure(
                "Semgrep returned a non-zero exit code after producing JSON.",
                completed,
            )
        return ScannerResult(name=self.name, status=status, message=message, findings=findings)


class GitleaksScanner:
    name = "gitleaks"

    def __init__(self, executable: str = "gitleaks", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="Gitleaks is not installed or not on PATH.",
                findings=[],
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "gitleaks-report.json"
            command = [
                executable,
                "detect",
                "--source",
                str(profile.root),
                "--no-git",
                "--redact",
                "--report-format",
                "json",
                "--report-path",
                str(report_path),
                "--exit-code",
                "0",
            ]
            completed = _run_command(command, self.timeout_seconds)
            if completed.returncode != 0:
                return ScannerResult(
                    name=self.name,
                    status="failed",
                    message=_format_process_failure("Gitleaks scan failed.", completed),
                    findings=[],
                )
            if not report_path.exists():
                return ScannerResult(
                    name=self.name,
                    status="completed",
                    message="Gitleaks completed with 0 finding(s).",
                    findings=[],
                )

            try:
                report = json.loads(report_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                return ScannerResult(
                    name=self.name,
                    status="failed",
                    message=f"Could not parse Gitleaks JSON output: {exc}",
                    findings=[],
                )

        findings = parse_gitleaks_report(report, profile.root)
        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"Gitleaks completed with {len(findings)} finding(s).",
            findings=findings,
        )


class BanditScanner:
    name = "bandit"

    def __init__(self, executable: str = "bandit", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        if not any(source.language == "Python" for source in profile.source_files):
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No Python source files were found.",
                findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="Bandit is not installed or not on PATH.",
                findings=[],
            )

        command = [
            executable,
            "-r",
            str(profile.root),
            "-f",
            "json",
            "-q",
        ]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="failed",
                message=_format_process_failure("Bandit produced no JSON output.", completed),
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name,
                status="failed",
                message=f"Could not parse Bandit JSON output: {exc}",
                findings=[],
            )

        findings = parse_bandit_report(report, profile.root)
        if completed.returncode in {0, 1}:
            return ScannerResult(
                name=self.name,
                status="completed",
                message=f"Bandit completed with {len(findings)} finding(s).",
                findings=findings,
            )
        return ScannerResult(
            name=self.name,
            status="failed",
            message=_format_process_failure(
                "Bandit returned a non-zero exit code after producing JSON.",
                completed,
            ),
            findings=findings,
        )


class OsvScanner:
    name = "osv"

    def __init__(self, executable: str = "osv-scanner", timeout_seconds: int = 240) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        if not profile.dependency_files:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No dependency manifest files were found.",
                findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="osv-scanner is not installed or not on PATH.",
                findings=[],
            )

        command = [
            executable,
            "scan",
            "source",
            "--format",
            "json",
            "--recursive",
            "--allow-no-lockfiles",
            str(profile.root),
        ]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="failed",
                message=_format_process_failure("osv-scanner produced no JSON output.", completed),
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name,
                status="failed",
                message=f"Could not parse osv-scanner JSON output: {exc}",
                findings=[],
            )

        findings = parse_osv_report(report, profile.root)
        if completed.returncode in {0, 1}:
            return ScannerResult(
                name=self.name,
                status="completed",
                message=f"osv-scanner completed with {len(findings)} finding(s).",
                findings=findings,
            )
        return ScannerResult(
            name=self.name,
            status="failed",
            message=_format_process_failure(
                "osv-scanner returned a non-zero exit code after producing JSON.",
                completed,
            ),
            findings=findings,
        )


class PipAuditScanner:
    name = "pip-audit"

    def __init__(self, executable: str = "pip-audit", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        requirement_files = [
            profile.root / dependency_file
            for dependency_file in profile.dependency_files
            if Path(dependency_file).name == "requirements.txt"
        ]
        if not requirement_files:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No requirements.txt files were found.",
                findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="pip-audit is not installed or not on PATH.",
                findings=[],
            )

        findings: list[Finding] = []
        failures: list[str] = []
        for requirement_file in requirement_files:
            command = [
                executable,
                "-r",
                str(requirement_file),
                "--format",
                "json",
                "--progress-spinner",
                "off",
            ]
            completed = _run_command(command, self.timeout_seconds)
            if not completed.stdout.strip():
                failures.append(_format_process_failure("pip-audit produced no JSON output.", completed))
                continue

            try:
                report = json.loads(completed.stdout)
            except json.JSONDecodeError as exc:
                failures.append(f"Could not parse pip-audit JSON output: {exc}")
                continue

            findings.extend(parse_pip_audit_report(report, requirement_file, profile.root))
            if completed.returncode not in {0, 1}:
                failures.append(
                    _format_process_failure(
                        f"pip-audit failed for {requirement_file.name}.",
                        completed,
                    )
                )

        if failures:
            return ScannerResult(
                name=self.name,
                status="failed",
                message=" ".join(failures),
                findings=findings,
            )
        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"pip-audit completed with {len(findings)} finding(s).",
            findings=findings,
        )


class CodeQLScanner:
    name = "codeql"

    def __init__(self, executable: str = "codeql", timeout_seconds: int = 900) -> None:
        self.executable = os.environ.get("AGENTAUDIT_CODEQL_EXECUTABLE", executable)
        self.timeout_seconds = _env_int("AGENTAUDIT_CODEQL_TIMEOUT_SECONDS", timeout_seconds)

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="CodeQL CLI is not installed or not on PATH. Install CodeQL and rerun with --scanner codeql.",
                findings=[],
            )

        languages = _codeql_languages(profile)
        if not languages:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="CodeQL does not support the detected language mix in this target.",
                findings=[],
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            temp_root = Path(temp_dir)
            all_findings: list[Finding] = []
            total_duration = 0.0

            # Analyze each language in its own database to avoid --db-cluster complexity
            for language in languages:
                database_dir = temp_root / f"codeql-db-{language}"
                sarif_path = temp_root / f"codeql-results-{language}.sarif"
                create_command = [
                    executable,
                    "database",
                    "create",
                    str(database_dir),
                    f"--language={language}",
                    "--source-root",
                    str(profile.root),
                    "--overwrite",
                ]
                build_command = _codeql_build_command(profile, [language])
                use_no_build = _codeql_supports_no_build([language])
                if use_no_build:
                    create_command.append("--build-mode=none")
                elif build_command:
                    create_command.extend(["--command", build_command])
                create = _run_command(
                    create_command,
                    self.timeout_seconds,
                    env=_codeql_environment(temp_root, no_build=use_no_build),
                )
                if create.returncode != 0:
                    continue

                analyze_command = [
                    executable,
                    "database",
                    "analyze",
                    str(database_dir),
                    _codeql_suite(language, executable),
                    "--format=sarif-latest",
                    "--output",
                    str(sarif_path),
                ]
                if _env_bool("AGENTAUDIT_CODEQL_DOWNLOAD_PACKS", True):
                    analyze_command.append("--download")
                analyze = _run_command(analyze_command, self.timeout_seconds)
                if analyze.returncode != 0:
                    continue
                if not sarif_path.exists():
                    continue
                try:
                    sarif = json.loads(sarif_path.read_text(encoding="utf-8", errors="ignore"))
                except json.JSONDecodeError:
                    continue

                lang_findings = parse_sarif_report(sarif, profile.root, self.name)
                all_findings.extend(lang_findings)

            if not all_findings and not any(
                (temp_root / f"codeql-db-{lang}").exists() for lang in languages
            ):
                return ScannerResult(
                    name=self.name,
                    status="failed",
                    message="CodeQL database creation failed for all languages.",
                    findings=[],
                )

        findings = all_findings
        return ScannerResult(
            name=self.name,
            status="completed",
            message=(
                f"CodeQL completed with {len(findings)} finding(s). "
                f"Languages: {', '.join(languages)}. "
                f"Build strategy: per-language database creation."
            ),
            findings=findings,
        )


class JoernScanner:
    name = "joern"

    def __init__(self, executable: str = "joern-parse", timeout_seconds: int = 600) -> None:
        self.executable = os.environ.get("AGENTAUDIT_JOERN_EXECUTABLE", executable)
        self.timeout_seconds = _env_int("AGENTAUDIT_JOERN_TIMEOUT_SECONDS", timeout_seconds)
        self.max_source_files = _env_int("AGENTAUDIT_JOERN_MAX_SOURCE_FILES", 500)
        self.query_timeout = _env_int("AGENTAUDIT_JOERN_QUERY_TIMEOUT_SECONDS", 30)
        self.query_errors: list[str] = []

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="Joern CLI is not installed or not on PATH. Install Joern to enable CPG-based cross-function analysis.",
                findings=[],
            )
        if not any(language in profile.languages for language in {"Java", "JavaScript", "TypeScript", "C", "C++", "C/C++", "PHP", "Python"}):
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No Joern-supported source language was detected.",
                findings=[],
            )
        if len(profile.source_files) > self.max_source_files:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message=(
                    f"Joern skipped because this target has {len(profile.source_files)} source files, "
                    f"above AGENTAUDIT_JOERN_MAX_SOURCE_FILES={self.max_source_files}. "
                    "Raise the limit or run a narrower source subtree for deep CPG analysis."
                ),
                findings=[],
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            cpg_path = Path(temp_dir) / "cpg.bin"
            completed = _run_command(
                [
                    executable,
                    str(profile.root),
                    "--output",
                    str(cpg_path),
                ],
                self.timeout_seconds,
            )
            if completed.returncode != 0:
                return ScannerResult(
                    name=self.name,
                    status="failed",
                    message=_format_process_failure("Joern CPG creation failed.", completed),
                    findings=[],
                )
            if not cpg_path.exists():
                return ScannerResult(
                    name=self.name,
                    status="failed",
                    message="Joern finished but did not produce a CPG file.",
                    findings=[],
                )

            findings = self._run_queries(cpg_path, profile)
            findings.extend(self._run_dataflow_queries(cpg_path, profile))

        total_queries = len(_JOERN_SECURITY_QUERIES)
        successful = len({f.metadata.get("_joern_query", "") for f in findings})
        query_note = f" Query errors: {' | '.join(self.query_errors[:3])}" if self.query_errors else ""
        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"Joern CPG + queries completed: {successful}/{total_queries} queries returned findings, {len(findings)} total finding(s).{query_note}",
            findings=findings,
        )

    def _run_queries(self, cpg_path: Path, profile: RepositoryProfile) -> list[Finding]:
        joern_query = _resolve_executable("joern-query") or _resolve_executable("joern")
        if not joern_query:
            return []

        findings: list[Finding] = []
        for query_def in _JOERN_SECURITY_QUERIES:
            try:
                if Path(joern_query).name.lower().startswith("joern") and "query" not in Path(joern_query).name.lower():
                    name_pattern = _joern_name_pattern(query_def["cpgql"])
                    if name_pattern is None:
                        self.query_errors.append(
                            f"{query_def['title']}: skipped because this Joern script adapter supports call queries only."
                        )
                        continue
                    script = _joern_export_script(joern_query)
                    env = os.environ.copy()
                    env["AGENTAUDIT_JOERN_CPG"] = str(cpg_path).replace("\\", "/")
                    env["AGENTAUDIT_JOERN_PATTERN"] = name_pattern
                    completed = _run_command([joern_query, "--script", str(script), "--nocolors"], self.query_timeout, env=env)
                else:
                    completed = _run_command(
                        [joern_query, "--cpg", str(cpg_path), _joern_location_query(query_def["cpgql"])],
                        self.query_timeout,
                    )
                if completed.returncode != 0:
                    continue
                output = completed.stdout.strip()
                if not output:
                    continue
                for location in _parse_joern_locations(output):
                    if not location:
                        continue
                    finding_id = hashlib.sha1(
                        f"{query_def['category']}:{location['path']}:{location['line']}:{profile.root}".encode()
                    ).hexdigest()[:12]
                    findings.append(Finding(
                        finding_id=finding_id,
                        title=f"{query_def['title']}: {location['code'][:80]}",
                        category=query_def["category"],
                        severity=query_def["severity"],
                        confidence=query_def["confidence"],
                        file_path=_joern_file_path(location["path"], profile),
                        line=location["line"],
                        snippet=location["code"][:200],
                        evidence=f"Joern CPGQL query matched: {query_def['cpgql'][:80]}",
                        recommendation=query_def["recommendation"],
                        scanner="joern",
                        metadata={"_joern_query": query_def["title"], "cpgql": query_def["cpgql"]},
                    ))
            except Exception as exc:
                self.query_errors.append(f"{query_def['title']}: {type(exc).__name__}: {exc}")
                continue
        return findings

    def _run_dataflow_queries(self, cpg_path: Path, profile: RepositoryProfile) -> list[Finding]:
        joern_flow = _resolve_executable("joern-flow")
        if not joern_flow:
            self.query_errors.append(
                "joern-flow: skipped - joern-flow CLI not found on PATH. "
                "Install Joern with dataflow support or set AGENTAUDIT_JOERN_EXECUTABLE. "
                "Source-to-sink data flow analysis is unavailable."
            )
            return []

        findings: list[Finding] = []
        for query_def in _JOERN_DATAFLOW_QUERIES:
            try:
                src = query_def["src"].split("|", 1)[0]
                dst = query_def["dst"].split("|", 1)[0]
                depth = str(query_def.get("depth", 5))
                cmd = [joern_flow, src, dst, str(cpg_path), "--depth", depth, "--verbose"]
                if query_def.get("src_param"):
                    cmd.extend(["--src-param", str(query_def["src_param"])])
                if query_def.get("dst_param"):
                    cmd.extend(["--dst-param", str(query_def["dst_param"])])
                completed = _run_command(cmd, self.query_timeout)
                if completed.returncode != 0:
                    continue
                output = completed.stdout.strip()
                if not output:
                    continue

                # Parse flow path results (path:line format)
                flow_locations = _parse_joern_flow_output(output)
                for location in flow_locations:
                    if not location:
                        continue
                    finding_id = hashlib.sha1(
                        f"dataflow-{query_def['category']}:{location['path']}:{location['line']}:{profile.root}".encode()
                    ).hexdigest()[:12]
                    code_flow_from_joern = [
                        {"path": loc["path"], "line": loc["line"]}
                        for loc in flow_locations
                        if loc
                    ][:20]
                    findings.append(Finding(
                        finding_id=finding_id,
                        title=f"{query_def['title']}: {location.get('code', '')[:80]}",
                        category=query_def["category"],
                        severity=query_def["severity"],
                        confidence=query_def["confidence"],
                        file_path=_joern_file_path(location["path"], profile),
                        line=location.get("line", 1),
                        snippet=location.get("code", "")[:200],
                        evidence=f"Joern dataflow path: {src} -> {dst} (depth={depth}), {len(flow_locations)} step(s)",
                        recommendation=query_def["recommendation"],
                        scanner="joern-dataflow",
                        metadata={
                            "_joern_query": query_def["title"],
                            "src": src,
                            "dst": dst,
                            "flow_type": "path",
                            "code_flow": code_flow_from_joern,
                        },
                    ))

                # Parse source/sink summary when no full paths are found
                summary = _parse_joern_flow_summary(output)
                if summary and not flow_locations:
                    source_count = summary.get("sources", 0)
                    sink_count = summary.get("sinks", 0)
                    if source_count > 0 and sink_count > 0:
                        finding_id = hashlib.sha1(
                            f"dataflow-summary-{query_def['category']}:{src}:{dst}:{profile.root}".encode()
                        ).hexdigest()[:12]
                        findings.append(Finding(
                            finding_id=finding_id,
                            title=f"{query_def['title']}: {source_count} source(s), {sink_count} sink(s) detected",
                            category=query_def["category"],
                            severity=query_def["severity"],
                            confidence="Low",
                            file_path="",
                            line=0,
                            snippet=f"Joern identified {source_count} source(s) matching '{src}' and {sink_count} sink(s) matching '{dst}' but could not trace complete flow paths at depth={depth}.",
                            evidence=f"Joern dataflow summary: {source_count} sources, {sink_count} sinks (depth={depth})",
                            recommendation=query_def["recommendation"],
                            scanner="joern-dataflow",
                            metadata={"_joern_query": query_def["title"], "src": src, "dst": dst, "flow_type": "summary", "sources": source_count, "sinks": sink_count},
                        ))
            except Exception as exc:
                self.query_errors.append(f"dataflow-{query_def['title']}: {type(exc).__name__}: {exc}")
                continue
        return findings


def _joern_location_query(cpgql: str) -> str:
    """Render CPGQL nodes as a stable path:line:code record for Windows-safe parsing."""
    return f'({cpgql}).map(node => s"${{node.file.name}}:${{node.lineNumber}}:${{node.code}}").mkString("\\n")'


def _parse_joern_locations(output: str) -> list[dict[str, Any]]:
    locations: list[dict[str, Any]] = []
    pattern = re.compile(r"^(?P<path>.+):(?P<line>\d+):(?P<code>.*)$")
    iterator_pattern = re.compile(r"^(?P<path><[^>]+>):Some\((?P<line>\d+)\):(?P<code>.*)$")
    for raw_line in output.splitlines():
        line = raw_line.strip().strip('"')
        if not line or line.startswith("res"):
            continue
        match = pattern.match(line) or iterator_pattern.match(line)
        if not match:
            continue
        locations.append({
            "path": match.group("path"),
            "line": int(match.group("line")),
            "code": match.group("code"),
        })
    return locations


def _parse_joern_flow_output(output: str) -> list[dict[str, Any]]:
    locations: list[dict[str, Any]] = []
    flow_pattern = re.compile(r"(?P<path>[^\s:]+):(?P<line>\d+)")
    skip_prefixes = ("[INFO", "[WARN", "[DONE", "Loading", "Closing", "Number of", "Analysis depth", "Determining")
    for raw_line in output.splitlines():
        line = raw_line.strip()
        if not line or any(line.startswith(p) for p in skip_prefixes):
            continue
        match = flow_pattern.search(line)
        if not match:
            continue
        locations.append({
            "path": match.group("path"),
            "line": int(match.group("line")),
            "code": line[:200],
        })
    return locations[:50]


def _parse_joern_flow_summary(output: str) -> dict[str, int]:
    source_pattern = re.compile(r"Number of sources:\s*(?P<count>\d+)")
    sink_pattern = re.compile(r"Number of sinks:\s*(?P<count>\d+)")
    sources = 0
    sinks = 0
    for line in output.splitlines():
        m = source_pattern.search(line)
        if m:
            sources = int(m.group("count"))
        m = sink_pattern.search(line)
        if m:
            sinks = int(m.group("count"))
    if sources or sinks:
        return {"sources": sources, "sinks": sinks}
    return {}


def _joern_export_script(executable: str) -> Path:
    root = Path(executable).resolve().parent
    candidates = [root / "scripts" / "agentaudit-export.sc", root.parent / "scripts" / "agentaudit-export.sc"]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("AgentAudit Joern export script was not found.")


def _joern_name_pattern(cpgql: str) -> str | None:
    match = re.search(r'cpg\.call\.name\("(?P<pattern>[^"]+)"\)', cpgql)
    if not match:
        return None
    # Joern 4.x accepts a single name regex here but treats alternation
    # inconsistently for some language frontends. Prefer the first concrete
    # sink token over returning every call in the CPG.
    pattern = match.group("pattern").split("|", 1)[0]
    token = pattern.replace(".*", "").strip()
    return token or pattern


def _joern_file_path(path: str, profile: RepositoryProfile) -> str:
    if path.startswith("<") and len(profile.source_files) == 1:
        return profile.source_files[0].relative_path
    return _relative_path(path, profile.root)


_JOERN_SECURITY_QUERIES: list[dict[str, str]] = [
    {
        "title": "SQL Injection Sink",
        "category": "SQL Injection",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "Use parameterized queries or an ORM instead of string concatenation.",
        "cpgql": "cpg.call.name(\".*execute.*|.*query.*\").argument(1).isLiteral.l",
    },
    {
        "title": "Command Injection Sink",
        "category": "Command Injection",
        "severity": "Critical",
        "confidence": "Medium",
        "recommendation": "Avoid passing user input to system/exec/popen; use subprocess with shell=False.",
        "cpgql": "cpg.call.name(\".*system.*|.*exec.*|.*popen.*|.*subprocess.*\").argument.isCall.l",
    },
    {
        "title": "Dangerous eval",
        "category": "Dangerous Evaluation",
        "severity": "Critical",
        "confidence": "High",
        "recommendation": "Never pass user-controlled strings to eval/exec.",
        "cpgql": "cpg.call.name(\"eval|exec\").argument.l",
    },
    {
        "title": "Hardcoded Credentials",
        "category": "Hardcoded Credentials",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "Move secrets to environment variables or a secrets manager.",
        "cpgql": "cpg.assignment.target.name(\".*password.*|.*secret.*|.*token.*|.*api_key.*\").source.isLiteral.l",
    },
    {
        "title": "Path Traversal",
        "category": "Path Traversal",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "Validate and sanitize file paths; use os.path.realpath and check base directory.",
        "cpgql": "cpg.call.name(\".*open.*|.*readFile.*|.*writeFile.*|.*fopen.*\").argument(1).isCall.l",
    },
    {
        "title": "Unvalidated Redirect",
        "category": "Open Redirect",
        "severity": "Medium",
        "confidence": "Medium",
        "recommendation": "Validate redirect targets against an allowlist.",
        "cpgql": "cpg.call.name(\".*redirect.*|.*sendRedirect.*|.*header.*location.*\").argument.l",
    },
    {
        "title": "Deserialization Sink",
        "category": "Insecure Deserialization",
        "severity": "Critical",
        "confidence": "Medium",
        "recommendation": "Avoid deserializing untrusted data; use safe serialization formats.",
        "cpgql": "cpg.call.name(\".*readObject.*|.*unserialize.*|.*pickle.load.*|.*yaml.load.*\").argument.l",
    },
    {
        "title": "XXE Sink",
        "category": "XXE",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "Disable external entity processing in XML parsers.",
        "cpgql": "cpg.call.name(\".*parseXML.*|.*DocumentBuilder.*|.*SAXParser.*|.*xml.parse.*\").argument.l",
    },
]

_JOERN_DATAFLOW_QUERIES: list[dict[str, str]] = [
    {
        "title": "Request to SQL Execution",
        "category": "SQL Injection",
        "severity": "Critical",
        "confidence": "High",
        "recommendation": "User input reaches SQL execution - use parameterized queries.",
        "src": "request",
        "dst": "execute",
        "depth": 5,
    },
    {
        "title": "Input to Command Execution",
        "category": "Command Injection",
        "severity": "Critical",
        "confidence": "High",
        "recommendation": "User input reaches command execution - use subprocess with shell=False.",
        "src": "request",
        "dst": "system",
        "depth": 5,
    },
    {
        "title": "Input to File Access",
        "category": "Path Traversal",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "User input reaches file operations - validate and normalize paths.",
        "src": "getenv",
        "dst": "open",
        "depth": 8,
    },
    {
        "title": "Input to Code Execution",
        "category": "Remote Code Execution",
        "severity": "Critical",
        "confidence": "High",
        "recommendation": "User input reaches code execution - never execute untrusted input.",
        "src": "request",
        "dst": "eval",
        "depth": 5,
    },
    {
        "title": "Environment to File Access",
        "category": "Path Traversal",
        "severity": "High",
        "confidence": "Medium",
        "recommendation": "Environment variable reaches file operations - validate paths.",
        "src": "getenv",
        "dst": "fopen",
        "depth": 8,
    },
    {
        "title": "Argument to System Call",
        "category": "Command Injection",
        "severity": "Critical",
        "confidence": "Medium",
        "recommendation": "Command-line argument reaches system call - validate and sanitize.",
        "src": "argv",
        "dst": "system",
        "depth": 8,
    },
]


class TrivyScanner:
    name = "trivy"

    def __init__(self, executable: str = "trivy", timeout_seconds: int = 300) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="Trivy is not installed or not on PATH.",
                findings=[],
            )

        command = [
            executable, "fs", "--format", "json", "--quiet", "--severity",
            "CRITICAL,HIGH,MEDIUM", str(profile.root),
        ]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="completed" if completed.returncode == 0 else "failed",
                message="Trivy produced no JSON output." if completed.returncode != 0 else "Trivy completed with 0 finding(s).",
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse Trivy JSON output: {exc}", findings=[],
            )

        findings = parse_trivy_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"Trivy completed with {len(findings)} finding(s).",
            findings=findings,
        )


class SyftScanner:
    name = "syft"

    def __init__(self, executable: str = "syft", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="Syft is not installed or not on PATH.", findings=[],
            )

        command = [executable, "scan", "--output", "json", str(profile.root)]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name, status="completed",
                message="Syft produced no output (no packages detected).", findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse Syft JSON output: {exc}", findings=[],
            )

        findings = parse_syft_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"Syft completed with {len(findings)} finding(s).",
            findings=findings,
        )


class GrypeScanner:
    name = "grype"

    def __init__(self, executable: str = "grype", timeout_seconds: int = 300) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="Grype is not installed or not on PATH.", findings=[],
            )

        command = [
            executable, "dir", str(profile.root),
            "--output", "json", "--fail-on", "critical",
        ]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="completed" if completed.returncode in (0, 1) else "failed",
                message="Grype produced no JSON output." if completed.returncode not in (0, 1) else "Grype completed with 0 finding(s).",
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse Grype JSON output: {exc}", findings=[],
            )

        findings = parse_grype_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"Grype completed with {len(findings)} finding(s).",
            findings=findings,
        )


class NucleiScanner:
    name = "nuclei"

    def __init__(self, executable: str = "nuclei", timeout_seconds: int = 600) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="Nuclei is not installed or not on PATH.", findings=[],
            )

        runtime = profile.runtime or {}
        target_url = runtime.get("start_command") or runtime.get("base_url")
        if not target_url:
            return ScannerResult(
                name=self.name, status="skipped",
                message="No running service URL detected for Nuclei to scan.", findings=[],
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "nuclei-report.json"
            command = [
                executable, "-u", str(target_url),
                "-json", "-o", str(output_path), "-silent",
            ]
            completed = _run_command(command, self.timeout_seconds)
            if completed.returncode not in (0, 1):
                return ScannerResult(
                    name=self.name, status="failed",
                    message=_format_process_failure("Nuclei scan failed.", completed), findings=[],
                )

            if not output_path.exists():
                return ScannerResult(
                    name=self.name, status="completed",
                    message="Nuclei completed with 0 finding(s).", findings=[],
                )

            try:
                lines = output_path.read_text(encoding="utf-8", errors="ignore").strip().split("\n")
            except OSError:
                return ScannerResult(
                    name=self.name, status="completed",
                    message="Nuclei completed with 0 finding(s).", findings=[],
                )

        findings = parse_nuclei_report(lines, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"Nuclei completed with {len(findings)} finding(s).",
            findings=findings,
        )


class NpmAuditScanner:
    name = "npm-audit"

    def __init__(self, executable: str = "npm", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        has_package_json = any(
            dep.endswith("package.json") for dep in profile.dependency_files
        )
        if not has_package_json:
            return ScannerResult(
                name=self.name, status="skipped",
                message="No package.json found for npm audit.", findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="npm is not installed or not on PATH.", findings=[],
            )

        command = [executable, "audit", "--json"]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name, status="completed",
                message="npm audit produced no output (no vulnerabilities).", findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse npm audit JSON output: {exc}", findings=[],
            )

        findings = parse_npm_audit_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"npm audit completed with {len(findings)} finding(s).",
            findings=findings,
        )


class ComposerAuditScanner:
    name = "composer-audit"

    def __init__(self, executable: str = "composer", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        has_composer = any(
            dep.endswith("composer.json") for dep in profile.dependency_files
        )
        if not has_composer:
            return ScannerResult(
                name=self.name, status="skipped",
                message="No composer.json found for composer audit.", findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="composer is not installed or not on PATH.", findings=[],
            )

        command = [executable, "audit", "--format", "json"]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name, status="completed",
                message="composer audit produced no output (no vulnerabilities).", findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse composer audit JSON output: {exc}", findings=[],
            )

        findings = parse_composer_audit_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"composer audit completed with {len(findings)} finding(s).",
            findings=findings,
        )


class GosecScanner:
    name = "gosec"

    def __init__(self, executable: str = "gosec", timeout_seconds: int = 1800) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        if "Go" not in profile.languages:
            return ScannerResult(
                name=self.name, status="skipped",
                message="No Go source files found.", findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name, status="skipped",
                message="gosec is not installed or not on PATH.", findings=[],
            )

        command = [executable, "-fmt", "json", "./..."]
        go_cache = Path(tempfile.gettempdir()) / "agentaudit-go-build-cache"
        go_cache.mkdir(parents=True, exist_ok=True)
        env = os.environ.copy()
        env["GOCACHE"] = str(go_cache)
        completed = _run_command(
            command,
            self.timeout_seconds,
            env=env,
            cwd=profile.root,
        )
        if not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="completed" if completed.returncode in (0, 1) else "failed",
                message="gosec completed with 0 finding(s)." if completed.returncode in (0, 1) else _format_process_failure("gosec failed.", completed),
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name, status="failed",
                message=f"Could not parse gosec JSON output: {exc}", findings=[],
            )

        findings = parse_gosec_report(report, profile.root)
        return ScannerResult(
            name=self.name, status="completed",
            message=f"gosec completed with {len(findings)} finding(s).",
            findings=findings,
        )


def parse_semgrep_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for result in report.get("results", []):
        extra = result.get("extra", {})
        metadata = extra.get("metadata", {})
        check_id = str(result.get("check_id", "semgrep.unknown"))
        path = _relative_path(result.get("path", ""), root)
        line = int(result.get("start", {}).get("line", 1))
        severity = _map_semgrep_severity(extra.get("severity"))
        title = str(extra.get("message") or check_id)
        snippet = str(extra.get("lines") or "").strip()
        category = _category_from_semgrep_metadata(metadata)

        findings.append(
            Finding(
                finding_id=_finding_id("semgrep", check_id, path, line),
                title=title,
                category=category,
                severity=severity,
                confidence="Medium",
                file_path=path,
                line=line,
                snippet=snippet,
                evidence=f"Semgrep rule `{check_id}` matched this code location.",
                recommendation="复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。",
                scanner="semgrep",
                metadata={"check_id": check_id, "semgrep_metadata": metadata},
            )
        )
    return findings


def _resolve_executable(name: str) -> str | None:
    try:
        found = shutil.which(name)
    except (PermissionError, OSError):
        found = None
    if found:
        return found

    if name.lower().endswith((".exe", ".bat", ".cmd")):
        executable_names = [name]
    else:
        executable_names = [f"{name}.exe", f"{name}.bat", f"{name}.cmd", name]
    project_root = Path(__file__).resolve().parents[3]
    base_dirs = [
        Path(sys.executable).resolve().parent,
        project_root / ".venv" / "Scripts",
        project_root / "tools" / "gitleaks",
        project_root / "tools" / "osv-scanner",
        project_root / "tools" / "codeql",
        project_root / "tools" / "joern" / "bin",
        project_root / "tools" / "joern",
        project_root / "tools" / "joern-cli" / "bin",
        project_root / "tools" / "joern-cli",
        project_root / "tools" / "trivy",
        project_root / "tools" / "syft",
        project_root / "tools" / "grype",
        project_root / "tools" / "nuclei",
        project_root / "tools" / "trufflehog",
        project_root / "tools" / "eslint" / "node_modules" / ".bin",
        project_root / "tools" / "gosec",
    ]
    for base_dir in base_dirs:
        for executable_name in executable_names:
            candidate = base_dir / executable_name
            try:
                if candidate.exists():
                    return str(candidate)
            except (PermissionError, OSError):
                continue
    return None


def _semgrep_command(
    executable: str,
    arguments: list[str],
    env: dict[str, str],
) -> list[str]:
    """Avoid recursive pip launchers in Anaconda-backed Windows venvs."""
    executable_path = Path(executable).resolve()
    venv_root = executable_path.parent.parent
    base_executable = Path(getattr(sys, "_base_executable", sys.executable)).resolve()
    if not (
        os.name == "nt"
        and executable_path.parent.name.lower() == "scripts"
        and (venv_root / "pyvenv.cfg").is_file()
    ):
        return [executable, *arguments]

    # The caller may itself be inside this venv or may be a base-interpreter
    # supervisor. In either case, invoke the real interpreter and import the
    # venv package directly instead of executing the recursive console shim.
    site_packages = venv_root / "Lib" / "site-packages"
    existing_pythonpath = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = os.pathsep.join(
        item for item in (str(site_packages), existing_pythonpath) if item
    )
    entrypoint = (
        "import sys; sys.argv[0]='semgrep'; "
        "from semgrep.console_scripts.pysemgrep import main; main()"
    )
    interpreter = (
        base_executable
        if base_executable != Path(sys.executable).resolve()
        else Path(sys.executable).resolve()
    )
    return [str(interpreter), "-c", entrypoint, *arguments]


def parse_bandit_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for result in report.get("results", []):
        test_id = str(result.get("test_id") or "bandit.unknown")
        test_name = str(result.get("test_name") or test_id)
        path = _relative_path(result.get("filename", ""), root)
        line = int(result.get("line_number") or 1)
        severity = _map_bandit_severity(result.get("issue_severity"))
        confidence = _title_case_or_default(result.get("issue_confidence"), "Medium")
        issue_text = str(result.get("issue_text") or test_name)
        snippet = str(result.get("code") or "").strip()

        findings.append(
            Finding(
                finding_id=_finding_id("bandit", test_id, path, line),
                title=issue_text,
                category=f"Bandit {test_id}",
                severity=severity,
                confidence=confidence,
                file_path=path,
                line=line,
                snippet=snippet,
                evidence=f"Bandit test `{test_id}` ({test_name}) reported this issue.",
                recommendation="复核该 Python 代码路径，优先替换危险 API 或加入严格输入校验。",
                scanner="bandit",
                metadata={
                    "test_id": test_id,
                    "test_name": test_name,
                    "more_info": result.get("more_info"),
                },
            )
        )
    return findings


def parse_gitleaks_report(report: list[dict[str, Any]] | dict[str, Any], root: Path) -> list[Finding]:
    raw_findings = report if isinstance(report, list) else report.get("findings", [])
    findings: list[Finding] = []
    for item in raw_findings:
        rule_id = str(item.get("RuleID") or item.get("rule_id") or "gitleaks.unknown")
        description = str(item.get("Description") or item.get("description") or rule_id)
        path = _relative_path(item.get("File") or item.get("file") or "", root)
        line = int(item.get("StartLine") or item.get("start_line") or 1)
        match = str(item.get("Match") or item.get("match") or "[redacted secret match]")

        findings.append(
            Finding(
                finding_id=_finding_id("gitleaks", rule_id, path, line),
                title=f"疑似泄露密钥：{description}",
                category="Secret Exposure",
                severity="Critical",
                confidence="High",
                file_path=path,
                line=line,
                snippet=match,
                evidence=f"Gitleaks rule `{rule_id}` detected a secret-like value.",
                recommendation="立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。",
                scanner="gitleaks",
                metadata={"rule_id": rule_id, "fingerprint": item.get("Fingerprint")},
            )
        )
    return findings


def parse_osv_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for result in report.get("results") or []:
        source = result.get("source", {})
        source_path = _relative_path(source.get("path") or source.get("name") or "dependency-manifest", root)
        for package_entry in result.get("packages", []):
            package = package_entry.get("package", {})
            package_name = str(package.get("name") or "unknown-package")
            package_version = str(package.get("version") or "unknown-version")
            for vulnerability in package_entry.get("vulnerabilities", []):
                vulnerability_id = str(vulnerability.get("id") or "OSV-UNKNOWN")
                summary = str(vulnerability.get("summary") or vulnerability_id)
                severity = _map_osv_severity(vulnerability)
                aliases = vulnerability.get("aliases") or []

                findings.append(
                    Finding(
                        finding_id=_finding_id("osv", vulnerability_id, source_path, 1),
                        title=f"{package_name}@{package_version} 存在已知漏洞：{summary}",
                        category="Dependency Vulnerability",
                        severity=severity,
                        confidence="High",
                        file_path=source_path,
                        line=1,
                        snippet=f"{package_name}=={package_version}",
                        evidence=(
                            f"osv-scanner reported `{vulnerability_id}`"
                            f"{' / ' + ', '.join(map(str, aliases)) if aliases else ''}."
                        ),
                        recommendation="升级到无漏洞版本；如暂不能升级，记录补偿控制并限制受影响功能暴露面。",
                        scanner="osv",
                        metadata={
                            "vulnerability_id": vulnerability_id,
                            "aliases": aliases,
                            "package": package,
                        },
                    )
                )
    return findings


def parse_pip_audit_report(report: dict[str, Any], manifest_path: Path, root: Path) -> list[Finding]:
    findings: list[Finding] = []
    manifest_relative_path = _relative_path(manifest_path, root)
    for dependency in report.get("dependencies", []):
        package_name = str(dependency.get("name") or "unknown-package")
        package_version = str(dependency.get("version") or "unknown-version")
        line = _find_dependency_line(manifest_path, package_name)
        for vulnerability in dependency.get("vulns", []):
            vulnerability_id = str(vulnerability.get("id") or "PYSEC-UNKNOWN")
            aliases = vulnerability.get("aliases") or []
            description = str(vulnerability.get("description") or vulnerability_id)
            fix_versions = vulnerability.get("fix_versions") or []

            findings.append(
                Finding(
                    finding_id=_finding_id("pip-audit", vulnerability_id, manifest_relative_path, line),
                    title=f"{package_name}=={package_version} 存在已知漏洞：{vulnerability_id}",
                    category="Dependency Vulnerability",
                    severity="High",
                    confidence="High",
                    file_path=manifest_relative_path,
                    line=line,
                    snippet=f"{package_name}=={package_version}",
                    evidence=(
                        f"pip-audit reported `{vulnerability_id}`"
                        f"{' / ' + ', '.join(map(str, aliases)) if aliases else ''}: {description}"
                    ),
                    recommendation=(
                        f"升级依赖到安全版本"
                        f"{'，可选版本：' + ', '.join(map(str, fix_versions)) if fix_versions else ''}。"
                    ),
                    scanner="pip-audit",
                    metadata={
                        "vulnerability_id": vulnerability_id,
                        "aliases": aliases,
                        "fix_versions": fix_versions,
                        "package_name": package_name,
                        "package_version": package_version,
                    },
                )
            )
    return findings


def parse_sarif_report(report: dict[str, Any], root: Path, scanner: str) -> list[Finding]:
    findings: list[Finding] = []
    for run in report.get("runs", []):
        driver = run.get("tool", {}).get("driver", {})
        rules = {str(rule.get("id")): rule for rule in driver.get("rules", [])}
        for result in run.get("results", []):
            rule_id = str(result.get("ruleId") or "sarif.unknown")
            rule = rules.get(rule_id, {})
            message = result.get("message", {})
            title = str(message.get("text") or rule.get("shortDescription", {}).get("text") or rule_id)
            locations = result.get("locations") or []
            physical = locations[0].get("physicalLocation", {}) if locations else {}
            artifact = physical.get("artifactLocation", {})
            region = physical.get("region", {})
            path = _relative_path(artifact.get("uri") or "unknown", root)
            line = int(region.get("startLine") or 1)
            tags = rule.get("properties", {}).get("tags") or ["Static Analysis"]
            findings.append(
                Finding(
                    finding_id=_finding_id(scanner, rule_id, path, line),
                    title=title,
                    category=str(tags[0]),
                    severity=_sarif_severity(rule, result),
                    confidence="Medium",
                    file_path=path,
                    line=line,
                    snippet=str(region.get("snippet", {}).get("text") or ""),
                    evidence=f"{scanner} SARIF rule `{rule_id}` reported this location.",
                    recommendation="复核跨文件调用链、数据源到危险 sink 的可达性，并优先采用参数化、白名单校验或安全 API。",
                    scanner=scanner,
                    metadata={
                        "rule_id": rule_id,
                        "help_uri": rule.get("helpUri"),
                        "code_flow": _sarif_code_flow(result, root),
                    },
                )
            )
    return findings


def _sarif_code_flow(result: dict[str, Any], root: Path) -> list[dict[str, Any]]:
    """Normalize SARIF thread-flow locations emitted by CodeQL and similar tools."""
    locations: list[dict[str, Any]] = []
    for code_flow in result.get("codeFlows") or []:
        for thread_flow in code_flow.get("threadFlows") or []:
            for item in thread_flow.get("locations") or []:
                location = item.get("location", {}) if isinstance(item, dict) else {}
                physical = location.get("physicalLocation", {}) if isinstance(location, dict) else {}
                artifact = physical.get("artifactLocation", {}) if isinstance(physical, dict) else {}
                region = physical.get("region", {}) if isinstance(physical, dict) else {}
                path = _relative_path(artifact.get("uri") or "unknown", root)
                line = int(region.get("startLine") or 1)
                message = location.get("message", {}) if isinstance(location, dict) else {}
                text = str(message.get("text") or item.get("message", {}).get("text") or "")
                locations.append({"path": path, "line": line, "message": text[:300]})
    return locations[:80]


def _run_command(
    command: list[str],
    timeout_seconds: int,
    env: dict[str, str] | None = None,
    cwd: Path | str | None = None,
) -> subprocess.CompletedProcess[str]:
    return run_managed_process(command, timeout_seconds, env=env, cwd=cwd)


def _relative_path(path_value: Any, root: Path) -> str:
    raw_path = Path(str(path_value))
    if not raw_path.is_absolute():
        return raw_path.as_posix()
    try:
        return raw_path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return raw_path.as_posix()


def _find_dependency_line(manifest_path: Path, package_name: str) -> int:
    normalized_name = _normalize_package_name(package_name)
    try:
        lines = manifest_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return 1
    for index, line in enumerate(lines, start=1):
        normalized_line = _normalize_package_name(line.split("==", 1)[0].split(">=", 1)[0])
        if normalized_line == normalized_name:
            return index
    return 1


def _normalize_package_name(value: str) -> str:
    return re.sub(r"[-_.]+", "-", value.strip().lower())


def _map_semgrep_severity(value: Any) -> str:
    mapping = {"ERROR": "High", "WARNING": "Medium", "INFO": "Low"}
    return mapping.get(str(value).upper(), "Medium")


def _map_bandit_severity(value: Any) -> str:
    mapping = {"HIGH": "High", "MEDIUM": "Medium", "LOW": "Low"}
    return mapping.get(str(value).upper(), "Medium")


def _map_osv_severity(vulnerability: dict[str, Any]) -> str:
    database_specific = vulnerability.get("database_specific", {})
    osv_severity = str(database_specific.get("severity") or "").upper()
    if osv_severity in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}:
        return osv_severity.title()

    severities = vulnerability.get("severity") or []
    for severity in severities:
        score = str(severity.get("score") or "")
        if score.startswith("CVSS:"):
            return _severity_from_cvss_vector(score)
    return "Medium"


def _severity_from_cvss_vector(vector: str) -> str:
    if "/AV:N/" in vector and "/AC:L/" in vector and "/PR:N/" in vector:
        return "High"
    return "Medium"


def _codeql_languages(profile: RepositoryProfile) -> list[str]:
    languages: list[str] = []
    if "Python" in profile.languages:
        languages.append("python")
    if "JavaScript" in profile.languages or "TypeScript" in profile.languages:
        languages.append("javascript-typescript")
    if "Java" in profile.languages:
        languages.append("java-kotlin")
    if "Go" in profile.languages:
        languages.append("go")
    if "C" in profile.languages or "C++" in profile.languages or "C/C++" in profile.languages:
        languages.append("c-cpp")
    if "C#" in profile.languages:
        languages.append("csharp")
    if "Ruby" in profile.languages:
        languages.append("ruby")
    return languages


def _codeql_build_command(profile: RepositoryProfile, languages: list[str]) -> str:
    configured = os.environ.get("AGENTAUDIT_CODEQL_BUILD_COMMAND", "").strip()
    if configured:
        return configured
    if len(languages) != 1:
        return ""
    language = languages[0]
    if language == "java-kotlin":
        if (profile.root / "gradlew").exists() or (profile.root / "gradlew.bat").exists():
            return "gradlew.bat build -x test" if os.name == "nt" else "./gradlew build -x test"
        if (profile.root / "pom.xml").exists():
            return "mvn -DskipTests package"
    if language == "c-cpp":
        if (profile.root / "CMakeLists.txt").exists():
            return "cmake -S . -B .agentaudit-codeql-build && cmake --build .agentaudit-codeql-build --parallel 2"
        if (profile.root / "Makefile").exists() or (profile.root / "makefile").exists():
            return "make -j2"
    return ""


def _codeql_supports_no_build(languages: list[str]) -> bool:
    no_build_languages = {
        "python",          # Python never requires compilation
        "javascript-typescript",
        "ruby",
        "csharp",
        "java-kotlin",    # Supported since CodeQL 2.14+
    }
    return bool(languages) and all(language in no_build_languages for language in languages)


def _codeql_environment(temp_root: Path, no_build: bool = False) -> dict[str, str]:
    env = os.environ.copy()
    if os.name != "nt":
        return env
    if no_build:
        return env
    shim_dir = temp_root / "python-launcher-shim"
    shim_dir.mkdir(parents=True, exist_ok=True)
    python_exe = str(Path(sys.executable).resolve()).replace('"', '""')
    shim = f'''@echo off
setlocal
if /I "%~1"=="-0p" (
  echo {python_exe}
  exit /b 0
)
if /I "%~1"=="-0" (
  echo -3.11-64 * {python_exe}
  exit /b 0
)
if /I "%~1"=="-3" shift
"{python_exe}" %*
'''
    (shim_dir / "py.cmd").write_text(shim, encoding="ascii")
    (shim_dir / "python.cmd").write_text(
        f'@echo off\r\n"{python_exe}" %*\r\n',
        encoding="ascii",
    )
    env["PATH"] = str(shim_dir) + os.pathsep + env.get("PATH", "")
    return env


def _codeql_suite(language: str, executable: str = "codeql") -> str:
    local_suite = _local_codeql_suite(language, executable)
    if local_suite:
        return str(local_suite)
    suite_by_language = {
        "javascript-typescript": "codeql/javascript-queries:codeql-suites/javascript-security-extended.qls",
        "java-kotlin": "codeql/java-queries:codeql-suites/java-security-extended.qls",
        "c-cpp": "codeql/cpp-queries:codeql-suites/cpp-security-extended.qls",
        "csharp": "codeql/csharp-queries:codeql-suites/csharp-security-extended.qls",
        "python": "codeql/python-queries:codeql-suites/python-security-extended.qls",
        "go": "codeql/go-queries:codeql-suites/go-security-extended.qls",
        "ruby": "codeql/ruby-queries:codeql-suites/ruby-security-extended.qls",
    }
    return suite_by_language[language]


def _local_codeql_suite(language: str, executable: str) -> Path | None:
    lang_dir_by_language = {
        "javascript-typescript": "javascript",
        "java-kotlin": "java",
        "c-cpp": "cpp",
        "csharp": "csharp",
        "python": "python",
        "go": "go",
        "ruby": "ruby",
    }
    language_dir = lang_dir_by_language.get(language)
    if not language_dir:
        return None

    executable_path = Path(executable).resolve()
    codeql_root = executable_path.parent if executable_path.name.lower().startswith("codeql") else executable_path
    candidates = [
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / f"{language_dir}-security-extended.qls",
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / f"{language}-security-extended.qls",
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / "security-extended.qls",
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / f"{language_dir}-security-and-quality.qls",
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / f"{language}-security-and-quality.qls",
        codeql_root / language_dir / "ql" / "src" / "codeql-suites" / "security-and-quality.qls",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def _env_bool(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return default
    try:
        return int(value)
    except ValueError:
        return default


def _sarif_severity(rule: dict[str, Any], result: dict[str, Any]) -> str:
    properties: dict[str, Any] = {}
    properties.update(rule.get("properties", {}))
    properties.update(result.get("properties", {}))
    raw = str(properties.get("security-severity") or properties.get("severity") or "").lower()
    try:
        score = float(raw)
    except ValueError:
        score = 0.0
    if score >= 9:
        return "Critical"
    if score >= 7 or raw in {"error", "high"}:
        return "High"
    if score >= 4 or raw in {"warning", "medium"}:
        return "Medium"
    if raw in {"note", "recommendation", "low"}:
        return "Low"
    return "Medium"


def _title_case_or_default(value: Any, default: str) -> str:
    text = str(value or "").strip()
    return text.title() if text else default


def _category_from_semgrep_metadata(metadata: dict[str, Any]) -> str:
    cwe = metadata.get("cwe")
    if isinstance(cwe, list) and cwe:
        return str(cwe[0])
    if isinstance(cwe, str) and cwe:
        return cwe
    category = metadata.get("category")
    return str(category) if category else "Static Analysis"


def _finding_id(scanner: str, rule_id: str, path: str, line: int) -> str:
    raw = f"{scanner}:{rule_id}:{path}:{line}".encode("utf-8")
    return hashlib.sha1(raw).hexdigest()[:12]


def _format_process_failure(message: str, completed: subprocess.CompletedProcess[str]) -> str:
    details = (completed.stderr or completed.stdout or "").strip()
    if details:
        return f"{message} Exit code: {completed.returncode}. Details: {details[:500]}"
    return f"{message} Exit code: {completed.returncode}."


def parse_trivy_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for result in report.get("Results", []):
        target = str(result.get("Target", "unknown"))
        target_type = str(result.get("Type", "unknown"))
        for vuln in result.get("Vulnerabilities", []):
            vuln_id = str(vuln.get("VulnerabilityID", "TRIVY-UNKNOWN"))
            pkg_name = str(vuln.get("PkgName", "unknown"))
            pkg_version = str(vuln.get("InstalledVersion", "unknown"))
            severity = _title_case_or_default(vuln.get("Severity"), "Medium")
            title = str(vuln.get("Title") or f"{pkg_name}@{pkg_version} {vuln_id}")
            fix_version = str(vuln.get("FixedVersion") or "")
            primary_path = str(vuln.get("PkgPath") or target)

            findings.append(Finding(
                finding_id=_finding_id("trivy", vuln_id, primary_path, 1),
                title=title,
                category="Dependency Vulnerability",
                severity=severity,
                confidence="High",
                file_path=_relative_path(primary_path, root),
                line=1,
                snippet=f"{pkg_name}=={pkg_version}",
                evidence=f"Trivy reported {vuln_id} in {target_type} target {target}.",
                recommendation=f"升级 {pkg_name} 到 {fix_version}。" if fix_version else "关注安全公告并升级依赖。",
                scanner="trivy",
                metadata={"vulnerability_id": vuln_id, "package": pkg_name, "fixed_version": fix_version},
            ))
    return findings


def parse_syft_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for artifact in report.get("artifacts", []):
        pkg_name = str(artifact.get("name", "unknown"))
        pkg_version = str(artifact.get("version", "unknown"))
        pkg_type = str(artifact.get("type", "unknown"))
        locations = artifact.get("locations", [])
        path = str(locations[0].get("path", "unknown")) if locations else "unknown"
        findings.append(Finding(
            finding_id=_finding_id("syft", f"{pkg_name}:{pkg_version}", path, 1),
            title=f"依赖发现: {pkg_name}@{pkg_version}",
            category="Dependency Discovery",
            severity="Info",
            confidence="High",
            file_path=_relative_path(path, root),
            line=1,
            snippet=f"{pkg_name}=={pkg_version}",
            evidence=f"Syft identified {pkg_name}@{pkg_version} ({pkg_type}).",
            recommendation="运行 Grype 或 Trivy 对该依赖进行漏洞扫描。",
            scanner="syft",
            metadata={"package": pkg_name, "version": pkg_version, "type": pkg_type},
        ))
    return findings


def parse_grype_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for match in report.get("matches", []):
        vuln = match.get("vulnerability", {})
        artifact = match.get("artifact", {})
        vuln_id = str(vuln.get("id", "GRYPE-UNKNOWN"))
        severity = _title_case_or_default(vuln.get("severity"), "Medium")
        pkg_name = str(artifact.get("name", "unknown"))
        pkg_version = str(artifact.get("version", "unknown"))
        fix_versions = [v.get("version", "") for v in vuln.get("fix", {}).get("versions", [])]
        fix_str = ", ".join(v for v in fix_versions if v)
        description = str(vuln.get("description", ""))[:200]

        findings.append(Finding(
            finding_id=_finding_id("grype", vuln_id, pkg_name, 1),
            title=f"{pkg_name}@{pkg_version} 存在已知漏洞: {vuln_id}",
            category="Dependency Vulnerability",
            severity=severity,
            confidence="High",
            file_path=_relative_path(str(artifact.get("locations", [{}])[0].get("path", "unknown")) if artifact.get("locations") else "unknown", root),
            line=1,
            snippet=f"{pkg_name}=={pkg_version}",
            evidence=f"Grype reported {vuln_id}: {description}",
            recommendation=f"升级 {pkg_name} 到 {fix_str}。" if fix_str else "关注安全公告并升级依赖。",
            scanner="grype",
            metadata={"vulnerability_id": vuln_id, "package": pkg_name, "fix_versions": fix_versions},
        ))
    return findings


def parse_nuclei_report(lines: list[str], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for line in lines:
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        template_id = str(entry.get("template-id", entry.get("templateID", "nuclei-unknown")))
        info = entry.get("info", {})
        name = str(info.get("name", template_id))
        severity = _title_case_or_default(info.get("severity"), "Medium")
        host = str(entry.get("host", entry.get("matched-at", "unknown")))
        matched = str(entry.get("matched-at", host))
        curl_cmd = str(entry.get("curl-command", ""))

        findings.append(Finding(
            finding_id=_finding_id("nuclei", template_id, matched, 1),
            title=name,
            category=str(info.get("tags", ["Dynamic Analysis"])[0]) if isinstance(info.get("tags"), list) and info.get("tags") else "Dynamic Analysis",
            severity=severity,
            confidence="Medium",
            file_path=_relative_path(matched, root),
            line=1,
            snippet=curl_cmd[:200] if curl_cmd else matched[:200],
            evidence=f"Nuclei template `{template_id}` matched at {matched}.",
            recommendation=str(info.get("remediation", "复核该发现并验证其可利用性。")),
            scanner="nuclei",
            metadata={"template_id": template_id, "type": str(entry.get("type", ""))},
        ))
    return findings


def parse_npm_audit_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    metadata = report.get("metadata", {})
    vulnerabilities = report.get("vulnerabilities", {})
    for vuln_name, vuln_info in vulnerabilities.items():
        if not isinstance(vuln_info, dict):
            continue
        severity = _title_case_or_default(vuln_info.get("severity"), "Medium")
        title = str(vuln_info.get("title", vuln_name))
        via = vuln_info.get("via", [])
        via_ids = []
        for v in via:
            if isinstance(v, dict):
                via_ids.append(str(v.get("source", v.get("url", ""))))
            elif isinstance(v, str):
                via_ids.append(v)
        fix_available = bool(vuln_info.get("fixAvailable"))

        findings.append(Finding(
            finding_id=_finding_id("npm-audit", vuln_name, "package.json", 1),
            title=f"npm 依赖漏洞: {vuln_name} - {title}",
            category="Dependency Vulnerability",
            severity=severity,
            confidence="High",
            file_path="package.json",
            line=1,
            snippet=vuln_name,
            evidence=f"npm audit: {vuln_name} via {', '.join(via_ids[:3])}",
            recommendation="运行 npm audit fix 自动修复。" if fix_available else "手动升级依赖或寻找替代包。",
            scanner="npm-audit",
            metadata={"package": vuln_name, "fix_available": fix_available, "via": via_ids[:5]},
        ))
    return findings


def parse_composer_audit_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for pkg_name, advisories in report.items():
        if not isinstance(advisories, list):
            continue
        for advisory in advisories:
            if not isinstance(advisory, dict):
                continue
            adv_id = str(advisory.get("advisoryId", advisory.get("cve", "COMPOSER-UNKNOWN")))
            title = str(advisory.get("title", adv_id))
            severity = _title_case_or_default(advisory.get("severity", advisory.get("riskLevel")), "Medium")
            link = str(advisory.get("link", ""))

            findings.append(Finding(
                finding_id=_finding_id("composer-audit", adv_id, pkg_name, 1),
                title=f"Composer 依赖漏洞: {pkg_name} - {title}",
                category="Dependency Vulnerability",
                severity=severity,
                confidence="High",
                file_path="composer.lock",
                line=1,
                snippet=pkg_name,
                evidence=f"composer audit: {adv_id} in {pkg_name}",
                recommendation=f"升级 {pkg_name}。参考: {link}" if link else f"升级 {pkg_name} 到安全版本。",
                scanner="composer-audit",
                metadata={"advisory_id": adv_id, "package": pkg_name, "link": link},
            ))
    return findings


def parse_gosec_report(report: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    issues = report.get("Issues", [])
    for issue in issues:
        rule_id = str(issue.get("rule_id", "GOSEC-UNKNOWN"))
        severity = _title_case_or_default(issue.get("severity"), "Medium")
        confidence = _title_case_or_default(issue.get("confidence"), "Medium")
        file_path = _relative_path(issue.get("file", ""), root)
        line_match = re.search(r"\d+", str(issue.get("line", 1)))
        line = int(line_match.group()) if line_match else 1
        details = str(issue.get("details", rule_id))
        code = str(issue.get("code", "")).strip()

        findings.append(Finding(
            finding_id=_finding_id("gosec", rule_id, file_path, line),
            title=details,
            category=f"GoSec {rule_id}",
            severity=severity,
            confidence=confidence,
            file_path=file_path,
            line=line,
            snippet=code[:200],
            evidence=f"gosec rule `{rule_id}` reported this issue.",
            recommendation="复核该 Go 代码路径，按 gosec 建议修复。",
            scanner="gosec",
            metadata={"rule_id": rule_id},
        ))
    return findings


class TruffleHogScanner:
    name = "trufflehog"

    def __init__(self, executable: str = "trufflehog", timeout_seconds: int = 300) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="TruffleHog is not installed or not on PATH.",
                findings=[],
            )

        command = [
            executable,
            "filesystem",
            "--no-update",
            "--json",
            str(profile.root),
        ]
        completed = _run_command(command, self.timeout_seconds)
        if completed.returncode != 0 and not completed.stdout.strip():
            return ScannerResult(
                name=self.name,
                status="failed",
                message=_format_process_failure("TruffleHog scan failed.", completed),
                findings=[],
            )

        findings: list[Finding] = []
        for line in completed.stdout.strip().split("\n"):
            line = line.strip()
            if not line:
                continue
            try:
                chunk = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(chunk, dict):
                continue
            for f in _parse_trufflehog_chunk(chunk, profile.root):
                findings.append(f)

        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"TruffleHog completed with {len(findings)} finding(s).",
            findings=findings,
        )


def _parse_trufflehog_chunk(chunk: dict[str, Any], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    result = chunk.get("result", chunk)
    if not isinstance(result, dict):
        return findings
    detector_name = str(result.get("detectorName", "trufflehog.unknown"))
    verified = bool(result.get("verified", False))
    raw_value = str(result.get("raw", ""))
    source_name = str(result.get("sourceName", ""))
    source_metadata = result.get("sourceMetadata", {})
    file_path = ""
    line = 1
    if isinstance(source_metadata, dict):
        data = source_metadata.get("Data", source_metadata)
        if isinstance(data, dict):
            file_path = _relative_path(data.get("File", data.get("file", "")), root)
            line = int(data.get("Line", data.get("line", 1)))

    findings.append(Finding(
        finding_id=_finding_id("trufflehog", detector_name, file_path, line),
        title=f"TruffleHog: {detector_name}",
        category="Secret Exposure",
        severity="Critical" if verified else "High",
        confidence="High" if verified else "Medium",
        file_path=file_path,
        line=line,
        snippet=raw_value[:200] if raw_value else source_name[:200],
        evidence=f"TruffleHog detector `{detector_name}` found a secret (verified={verified}).",
        recommendation="立即轮换该凭据，清理历史提交，并加入提交前密钥扫描。",
        scanner="trufflehog",
        metadata={"detector_name": detector_name, "verified": verified},
    ))
    return findings


class ESLintSecurityScanner:
    name = "eslint-security"

    def __init__(self, executable: str = "eslint", timeout_seconds: int = 180) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        if not any(source.language in {"JavaScript", "TypeScript"} for source in profile.source_files):
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No JavaScript/TypeScript source files found.",
                findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="ESLint is not installed or not on PATH.",
                findings=[],
            )

        command = [
            executable,
            "--plugin", "security",
            "--format", "json",
            str(profile.root),
        ]
        executable_path = Path(executable)
        if executable_path.parent.name == ".bin" and executable_path.parent.parent.name == "node_modules":
            command[1:1] = [
                "--resolve-plugins-relative-to",
                str(executable_path.parent.parent.parent),
            ]
        completed = _run_command(command, self.timeout_seconds)
        if not completed.stdout.strip():
            if completed.returncode == 0:
                return ScannerResult(
                    name=self.name,
                    status="completed",
                    message="ESLint security completed with 0 finding(s).",
                    findings=[],
                )
            return ScannerResult(
                name=self.name,
                status="failed",
                message=_format_process_failure("ESLint security produced no JSON output.", completed),
                findings=[],
            )

        try:
            report = json.loads(completed.stdout)
        except json.JSONDecodeError as exc:
            return ScannerResult(
                name=self.name,
                status="failed",
                message=f"Could not parse ESLint JSON output: {exc}",
                findings=[],
            )

        findings = parse_eslint_security_report(report, profile.root)
        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"ESLint security completed with {len(findings)} finding(s).",
            findings=findings,
        )


def parse_eslint_security_report(report: list[dict[str, Any]], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    if not isinstance(report, list):
        return findings
    for file_result in report:
        file_path = _relative_path(file_result.get("filePath", ""), root)
        for message in file_result.get("messages", []):
            rule_id = str(message.get("ruleId", "eslint-security.unknown"))
            line = int(message.get("line", 1))
            severity = "High" if message.get("severity", 1) == 2 else "Medium"
            desc = str(message.get("message", rule_id))

            findings.append(Finding(
                finding_id=_finding_id("eslint-security", rule_id, file_path, line),
                title=desc,
                category=_eslint_category(rule_id),
                severity=severity,
                confidence="Medium",
                file_path=file_path,
                line=line,
                snippet=desc[:200],
                evidence=f"ESLint security rule `{rule_id}` matched.",
                recommendation="复核该 JavaScript 代码路径，按安全建议修复。",
                scanner="eslint-security",
                metadata={"rule_id": rule_id},
            ))
    return findings


def _eslint_category(rule_id: str) -> str:
    category_map = {
        "detect-eval-with-expression": "Unsafe Evaluation",
        "detect-non-literal-require": "Command Injection",
        "detect-non-literal-fs-filename": "Path Traversal",
        "detect-object-injection": "XSS",
        "detect-possible-timing-attacks": "Authentication Bypass",
        "detect-pseudoRandomBytes": "Insecure Random",
        "detect-empty-buffer": "Buffer Overflow",
    }
    return category_map.get(rule_id, "Security Issue")


class PlaywrightProber:
    name = "playwright-prober"

    def __init__(self, executable: str = "npx", timeout_seconds: int = 120) -> None:
        self.executable = executable
        self.timeout_seconds = timeout_seconds

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        runtime = profile.runtime or {}
        if runtime.get("kind") == "unknown":
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="No runtime detected for Playwright probing.",
                findings=[],
            )

        executable = _resolve_executable(self.executable)
        if not executable:
            return ScannerResult(
                name=self.name,
                status="skipped",
                message="npx is not installed or not on PATH for Playwright.",
                findings=[],
            )

        base_url = f"http://127.0.0.1:{runtime.get('port', 8000)}"
        endpoints = _extract_probe_endpoints(profile)
        findings: list[Finding] = []

        for method, path in endpoints[:10]:
            url = base_url.rstrip("/") + path
            try:
                import urllib.request
                import urllib.error
                request = urllib.request.Request(url, method=method)
                with urllib.request.urlopen(request, timeout=8) as response:
                    body = response.read(500).decode("utf-8", errors="replace")
                    findings.append(Finding(
                        finding_id=_finding_id("playwright-prober", method, path, 0),
                        title=f"Playwright probe: {method} {path} -> {response.status}",
                        category="Security Issue",
                        severity="Info",
                        confidence="High",
                        file_path="",
                        line=0,
                        snippet=f"{method} {url} -> {response.status}: {body[:100]}",
                        evidence=f"Playwright HTTP probe: {method} {url} returned {response.status}.",
                        recommendation="Review the endpoint response for information disclosure or security misconfiguration.",
                        scanner="playwright-prober",
                        metadata={"method": method, "path": path, "status": response.status},
                    ))
            except (urllib.error.HTTPError, OSError):
                pass

        return ScannerResult(
            name=self.name,
            status="completed" if findings else "skipped",
            message=f"Playwright prober completed with {len(findings)} endpoint(s) reached.",
            findings=findings,
        )


def _extract_probe_endpoints(profile: RepositoryProfile) -> list[tuple[str, str]]:
    endpoints: list[tuple[str, str]] = [("GET", "/")]
    for entry in profile.entry_points:
        route = _extract_route_from_entry(str(entry.get("signature", "")))
        if route and ("GET", route) not in endpoints:
            endpoints.append(("GET", route))
    return endpoints[:20]


def _extract_route_from_entry(signature: str) -> str:
    import re
    match = re.search(r'["\'](?P<route>/[^"\']*)["\']', signature)
    if not match:
        return ""
    route = match.group("route")
    return route if route.startswith("/") else f"/{route}"
