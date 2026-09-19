from __future__ import annotations

from dataclasses import replace
import json
from pathlib import Path
from time import perf_counter
from typing import Protocol

from agentaudit.filtering import (
    assign_triage_tiers,
    dedup_findings as _dedup_findings,
    filter_findings as _filter_findings,
    separate_quality_vs_security,
)
from agentaudit.models import Finding, RepositoryProfile, ScannerResult
from agentaudit.progress import ProgressCallback
from agentaudit.scanners.external import (
    BanditScanner,
    CodeQLScanner,
    ComposerAuditScanner,
    ESLintSecurityScanner,
    GitleaksScanner,
    GosecScanner,
    GrypeScanner,
    JoernScanner,
    NpmAuditScanner,
    NucleiScanner,
    OsvScanner,
    PipAuditScanner,
    PlaywrightProber,
    SemgrepScanner,
    SyftScanner,
    TrivyScanner,
    TruffleHogScanner,
)
from agentaudit.scanners.rules import RuleBasedScanner


class Scanner(Protocol):
    name: str

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        ...


SCANNER_FACTORIES = {
    "rules": RuleBasedScanner,
    "semgrep": SemgrepScanner,
    "gitleaks": GitleaksScanner,
    "bandit": BanditScanner,
    "osv": OsvScanner,
    "pip-audit": PipAuditScanner,
    "codeql": CodeQLScanner,
    "joern": JoernScanner,
    "trivy": TrivyScanner,
    "syft": SyftScanner,
    "grype": GrypeScanner,
    "nuclei": NucleiScanner,
    "npm-audit": NpmAuditScanner,
    "composer-audit": ComposerAuditScanner,
    "gosec": GosecScanner,
    "trufflehog": TruffleHogScanner,
    "eslint-security": ESLintSecurityScanner,
    "playwright-prober": PlaywrightProber,
}


def scanner_choices() -> list[str]:
    return [*SCANNER_FACTORIES.keys(), "all"]


def run_scanners(
    profile: RepositoryProfile,
    selected_names: list[str] | None = None,
    mode: str = "standard",
    progress: ProgressCallback | None = None,
    artifact_dir: Path | None = None,
    include_tests: bool = False,
) -> tuple[list[Finding], list[ScannerResult], dict[str, int], list[Finding]]:
    scanners = _build_scanners(selected_names, mode)
    results: list[ScannerResult] = []
    findings: list[Finding] = []

    for scanner in scanners:
        if progress:
            progress("scanner-agent", "started", f"{scanner.name} started.")
        started_at = perf_counter()
        try:
            result = scanner.scan(profile)
        except Exception as exc:  # pragma: no cover - defensive boundary for plugins/tools.
            result = ScannerResult(
                name=scanner.name,
                status="failed",
                message=f"Scanner raised an unexpected error: {exc}",
                findings=[],
            )

        duration = perf_counter() - started_at
        result = replace(result, duration_seconds=duration)
        if artifact_dir is not None:
            artifact_path = _write_scanner_artifact(artifact_dir, result)
            result = replace(result, artifacts=[*result.artifacts, str(artifact_path)])
        results.append(result)
        findings.extend(result.findings)
        if progress:
            progress(
                "scanner-agent",
                result.status,
                f"{scanner.name} finished with {len(result.findings)} finding(s) in {duration:.2f}s. {result.message}",
            )

    raw_count = len(findings)
    filtered = _filter_findings(findings, include_tests=include_tests)
    filtered_count = len(filtered)
    deduped = _dedup_findings(filtered)
    deduped_count = len(deduped)
    security, quality = separate_quality_vs_security(deduped)
    security = assign_triage_tiers(security)

    stats = {
        "raw": raw_count,
        "after_filter": filtered_count,
        "after_dedup": deduped_count,
        "security": len(security),
        "quality": len(quality),
        "priority": sum(f.metadata.get("triage_tier") == "priority" for f in security),
        "review": sum(f.metadata.get("triage_tier") == "review" for f in security),
        "context": sum(f.metadata.get("triage_tier") == "context" for f in security),
    }

    if progress and raw_count != filtered_count:
        progress("filter-agent", "completed",
            f"Raw findings: {raw_count}, After filtering: {filtered_count}, "
            f"After dedup: {deduped_count}, Security: {len(security)}, Quality: {len(quality)}")

    return security, results, stats, quality


def _write_scanner_artifact(output_dir: Path, result: ScannerResult) -> Path:
    tool_dir = output_dir / "tool-execution"
    tool_dir.mkdir(parents=True, exist_ok=True)
    artifact_path = tool_dir / f"{result.name}-execution.json"
    payload = result.to_status_dict()
    payload["artifact_path"] = str(artifact_path)
    payload["findings"] = [finding.to_dict() for finding in result.findings]
    artifact_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return artifact_path


def _build_scanners(selected_names: list[str] | None, mode: str = "standard") -> list[Scanner]:
    names = selected_names or ["rules"]
    expanded_names: list[str] = []
    for name in names:
        if name == "all":
            expanded_names.extend(SCANNER_FACTORIES)
        else:
            expanded_names.append(name)

    scanners: list[Scanner] = []
    seen: set[str] = set()
    for name in expanded_names:
        if name in seen:
            continue
        if name == "joern" and selected_names and "joern" not in selected_names and mode not in {"deep", "research"}:
            continue
        seen.add(name)
        factory = SCANNER_FACTORIES[name]
        scanners.append(factory())
    return scanners


