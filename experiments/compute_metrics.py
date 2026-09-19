"""
Experiment metrics calculator for AgentAudit-LookSec.
Computes TP/FP/FN/Precision/Recall/F1 from experiment results against ground truth.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class GroundTruthEntry:
    cve_id: str
    project: str
    cwe: str
    vulnerability_type: str
    severity: str
    affected_files: list[str]
    affected_functions: list[str]
    description: str
    advisory_url: str
    nvd_url: str


@dataclass
class MatchResult:
    cve_id: str
    matched: bool
    partial: bool = False
    finding_id: str = ""
    finding_category: str = ""
    finding_file: str = ""
    finding_severity: str = ""
    match_reason: str = ""


@dataclass
class ExperimentMetrics:
    group_name: str
    total_ground_truth: int
    true_positives: int
    partial_true_positives: float
    false_positives: int
    false_negatives: int
    precision: float
    recall: float
    f1: float
    match_details: list[MatchResult] = field(default_factory=list)
    per_project: dict[str, dict[str, Any]] = field(default_factory=dict)


# Synonym mapping for vulnerability type matching
VULN_SYNONYMS: dict[str, set[str]] = {
    "SQL Injection": {"SQL Injection", "SQLi", "SQLi", "SQL Inject"},
    "Command Injection": {"Command Injection", "CMDi", "Command Inject", "OS Command Injection", "RCE"},
    "Path Traversal": {"Path Traversal", "Directory Traversal", "Path Traversal", "Arbitrary File Read"},
    "XSS": {"XSS", "Cross-Site Scripting", "Cross Site Scripting"},
    "SSRF": {"SSRF", "Server-Side Request Forgery"},
    "Open Redirect": {"Open Redirect", "URL Redirect", "Unvalidated Redirect"},
    "Buffer Overflow": {"Buffer Overflow", "Buffer Over-read", "Heap Overflow", "Stack Overflow"},
    "Integer Overflow": {"Integer Overflow", "Integer Wraparound"},
    "Weak Cryptography": {"Weak Cryptography", "Weak Crypto", "Insecure Crypto", "Weak Encryption"},
    "Sensitive Information Exposure": {"Sensitive Information Exposure", "Information Leak", "Info Disclosure", "Information Exposure"},
    "Permission Bypass": {"Permission Bypass", "Authorization Bypass", "AuthZ Bypass", "Incorrect Authorization"},
    "Authentication Bypass": {"Authentication Bypass", "AuthN Bypass", "Auth Bypass"},
    "Dangerous Configuration": {"Dangerous Configuration", "Insecure Configuration", "Misconfiguration"},
    "Hardcoded Credentials": {"Hardcoded Credentials", "Hardcoded Secret", "Hardcoded Key", "Secret Exposure"},
}


def _types_match(finding_category: str, ground_truth_type: str) -> bool:
    """Check if a finding category matches a ground truth vulnerability type."""
    finding_lower = finding_category.lower().strip()
    gt_lower = ground_truth_type.lower().strip()
    if finding_lower == gt_lower:
        return True
    for canonical, synonyms in VULN_SYNONYMS.items():
        if gt_lower in {s.lower() for s in synonyms} or gt_lower == canonical.lower():
            if finding_lower in {s.lower() for s in synonyms} or finding_lower == canonical.lower():
                return True
    # Fuzzy: check if key words overlap
    gt_words = set(gt_lower.split())
    finding_words = set(finding_lower.split())
    if gt_words & finding_words:
        return True
    return False


def _files_match(finding_file: str, affected_files: list[str]) -> bool:
    """Check if a finding file path matches any affected file in ground truth."""
    finding_normalized = finding_file.replace("\\", "/").lower()
    for affected in affected_files:
        affected_normalized = affected.replace("\\", "/").lower()
        # Check if the affected file path is a suffix of the finding file path
        if finding_normalized.endswith(affected_normalized):
            return True
        # Check basename match
        if Path(finding_normalized).name == Path(affected_normalized).name:
            return True
    return False


def _severity_rank(severity: str) -> int:
    return {"Critical": 4, "High": 3, "Medium": 2, "Low": 1, "Info": 0}.get(severity, 0)


def load_ground_truth(path: Path) -> list[GroundTruthEntry]:
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = []
    for v in data.get("vulnerabilities", []):
        entries.append(GroundTruthEntry(
            cve_id=v["id"],
            project=v["project"],
            cwe=v.get("cwe", ""),
            vulnerability_type=v.get("vulnerability_type", ""),
            severity=v.get("severity", "Medium"),
            affected_files=v.get("affected_files", []),
            affected_functions=v.get("affected_functions", []),
            description=v.get("description", ""),
            advisory_url=v.get("advisory_url", ""),
            nvd_url=v.get("nvd_url", ""),
        ))
    return entries


def load_findings(report_json: Path) -> list[dict[str, Any]]:
    if not report_json.exists():
        return []
    data = json.loads(report_json.read_text(encoding="utf-8"))
    return data.get("findings", [])


def compute_metrics(
    ground_truth: list[GroundTruthEntry],
    findings: list[dict[str, Any]],
    group_name: str = "experiment",
) -> ExperimentMetrics:
    matched_gt: set[str] = set()
    matched_findings: set[str] = set()
    partial_matches: list[tuple[str, str]] = []
    match_details: list[MatchResult] = []

    for gt in ground_truth:
        best_match = None
        best_partial = False
        for i, f in enumerate(findings):
            f_id = f.get("finding_id", f"finding-{i}")
            if f_id in matched_findings:
                continue
            category_match = _types_match(f.get("category", ""), gt.vulnerability_type)
            file_match = _files_match(f.get("file_path", ""), gt.affected_files)
            if category_match and file_match:
                f_sev = _severity_rank(f.get("severity", "Low"))
                gt_sev = _severity_rank(gt.severity)
                is_partial = f_sev < gt_sev
                if best_match is None or (not best_partial and is_partial) or (not is_partial):
                    best_match = f_id
                    best_partial = is_partial
                    match_details.append(MatchResult(
                        cve_id=gt.cve_id,
                        matched=True,
                        partial=is_partial,
                        finding_id=f_id,
                        finding_category=f.get("category", ""),
                        finding_file=f.get("file_path", ""),
                        finding_severity=f.get("severity", ""),
                        match_reason=f"Category match + File match" + (" (partial: severity lower)" if is_partial else ""),
                    ))
                break

        if best_match:
            matched_gt.add(gt.cve_id)
            matched_findings.add(best_match)
            if best_partial:
                partial_matches.append((gt.cve_id, best_match))
        else:
            match_details.append(MatchResult(
                cve_id=gt.cve_id,
                matched=False,
                match_reason="No matching finding found",
            ))

    tp = len(matched_gt) - len(partial_matches)
    partial_tp = len(partial_matches) * 0.5
    effective_tp = tp + partial_tp
    fp = len(findings) - len(matched_findings)
    fn = len(ground_truth) - len(matched_gt)

    precision = effective_tp / (effective_tp + fp) if (effective_tp + fp) > 0 else 0.0
    recall = effective_tp / (effective_tp + fn) if (effective_tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0

    return ExperimentMetrics(
        group_name=group_name,
        total_ground_truth=len(ground_truth),
        true_positives=tp,
        partial_true_positives=partial_tp,
        false_positives=fp,
        false_negatives=fn,
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1=round(f1, 4),
        match_details=match_details,
    )


def compute_fast20_metrics(results_dir: Path) -> dict[str, Any]:
    """Compute metrics for the fast-20 experiment group."""
    batch_report = results_dir / "batch-report.json"
    if not batch_report.exists():
        return {"error": "batch-report.json not found"}

    data = json.loads(batch_report.read_text(encoding="utf-8"))
    total = data.get("total_targets", 0)
    scanned = data.get("scanned_targets", 0)
    failed = data.get("failed_targets", 0)
    findings = data.get("total_findings", 0)
    severity = data.get("severity_counts", {})

    success_rate = scanned / total if total > 0 else 0.0
    scanner_statuses = data.get("scanner_status_counts", {})

    per_target = []
    for t in data.get("target_results", []):
        per_target.append({
            "name": t.get("name", ""),
            "status": t.get("status", ""),
            "source_files": t.get("source_files", 0),
            "findings": t.get("findings", 0),
            "severity_counts": t.get("severity_counts", {}),
            "scanner_statuses": t.get("scanner_statuses", {}),
            "scanner_findings": t.get("scanner_findings", {}),
        })

    return {
        "group": "fast-20",
        "total_targets": total,
        "scanned_targets": scanned,
        "failed_targets": failed,
        "success_rate": round(success_rate, 4),
        "total_findings": findings,
        "severity_counts": severity,
        "scanner_status_counts": scanner_statuses,
        "per_target": per_target,
    }


def compute_deep5_metrics(results_dir: Path) -> dict[str, Any]:
    """Compute metrics for the deep-5 experiment group."""
    projects = ["maccms10", "django", "express", "gogs", "openvpn"]
    per_project = {}
    for proj in projects:
        report = results_dir / proj / "audit-report.json"
        if not report.exists():
            per_project[proj] = {"status": "missing"}
            continue
        data = json.loads(report.read_text(encoding="utf-8"))
        findings = data.get("findings", [])
        evidence_graphs = data.get("evidence_graphs", [])
        reviews = data.get("reviews", [])

        decisions = {}
        for g in evidence_graphs:
            d = g.get("decision", "Unknown")
            decisions[d] = decisions.get(d, 0) + 1

        coverage_values = [g.get("coverage", 0.0) for g in evidence_graphs]
        avg_coverage = sum(coverage_values) / len(coverage_values) if coverage_values else 0.0

        per_project[proj] = {
            "status": "completed",
            "findings_count": len(findings),
            "evidence_graphs": len(evidence_graphs),
            "reviews_count": len(reviews),
            "decision_distribution": decisions,
            "avg_evidence_coverage": round(avg_coverage, 4),
            "severity_counts": _count_severities(findings),
        }

    return {"group": "deep-5", "per_project": per_project}


def compute_runtime3_metrics(results_dir: Path) -> dict[str, Any]:
    """Compute metrics for the runtime-3 experiment group."""
    projects = ["flask", "express", "maccms10"]
    per_project = {}
    for proj in projects:
        runtime_json = results_dir / proj / "runtime" / "runtime-execution.json"
        if not runtime_json.exists():
            per_project[proj] = {"status": "no_runtime_data"}
            continue
        data = json.loads(runtime_json.read_text(encoding="utf-8"))
        # RuntimeProbeExecutor writes an ordered event list. Accept the old
        # dictionary shape for backwards compatibility, but never invent a
        # successful probe when an event is absent.
        events = data if isinstance(data, list) else data.get("events", [])
        by_step: dict[str, list[dict[str, Any]]] = {}
        for event in events:
            if isinstance(event, dict):
                by_step.setdefault(str(event.get("step", "")), []).append(event)

        def process_ok(step: str) -> bool:
            return any(event.get("returncode") == 0 for event in by_step.get(step, []))

        build_ok = process_ok("docker-build") or process_ok("docker-compose-up")
        run_ok = process_ok("docker-run") or process_ok("docker-compose-up")
        exited_early = bool(by_step.get("container-exited-early"))
        health_ok = any(
            bool(event.get("ready"))
            for event in by_step.get("wait-service-health", [])
        ) or any(
            isinstance(event.get("status"), int) and 100 <= event["status"] < 600
            for event in by_step.get("health-check", [])
        )
        probe_ok = any(
            isinstance(event.get("status"), int) and 100 <= event["status"] < 600
            for event in by_step.get("http-probe", [])
        )
        logs_ok = any(process_ok(step) for step in ("docker-logs", "docker-compose-logs", "docker-logs-final", "docker-compose-logs-final"))
        cleanup_ok = any(process_ok(step) for step in ("docker-rm", "docker-compose-down"))
        status = "verified_reachable" if probe_ok else "not_reachable"
        if not build_ok or not run_ok or exited_early:
            status = "execution_failed"
        per_project[proj] = {
            "status": status,
            "docker_build_success": build_ok,
            "container_start_success": run_ok and not exited_early,
            "health_check_success": health_ok,
            "http_probe_success": probe_ok,
            "log_collection_success": logs_ok,
            "container_cleanup_success": cleanup_ok,
        }

    return {"group": "runtime-3", "per_project": per_project}


def _count_severities(findings: list[dict]) -> dict[str, int]:
    counts: dict[str, int] = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0, "Info": 0}
    for f in findings:
        sev = f.get("severity", "Info")
        counts[sev] = counts.get(sev, 0) + 1
    return counts


def validate_ground_truth_dataset(path: Path) -> tuple[bool, list[str]]:
    """Refuse formal accuracy metrics until the vulnerable revisions are proven."""
    data = json.loads(path.read_text(encoding="utf-8"))
    problems: list[str] = []
    if data.get("dataset_status") != "verified":
        problems.append("dataset_status is not 'verified'")
    for entry in data.get("vulnerabilities", []):
        identifier = str(entry.get("id") or "unknown")
        for key in ("id", "vulnerable_tag", "fix_commit", "affected_files", "advisory_url"):
            if not entry.get(key):
                problems.append(f"{identifier}: missing {key}")
        commit = str(entry.get("fix_commit") or "")
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            problems.append(f"{identifier}: fix_commit is not a 40-character SHA")
        if re.search(r"(?:a1b2c3|b1c2d3|d8a4c0|e1f2a3|f1a2b3|a3a9bf)", commit):
            problems.append(f"{identifier}: fix_commit looks like a placeholder")
    return not problems, problems


def _reports_for_ground_truth(vuln_dir: Path, entry: GroundTruthEntry) -> list[dict[str, Any]]:
    """Load only reports belonging to the entry's project, never all projects."""
    expected_root = ""
    for raw in json.loads((vuln_dir.parent.parent / "vulnerable-set.json").read_text(encoding="utf-8")).get("vulnerabilities", []):
        if raw.get("id") == entry.cve_id:
            expected_root = str(raw.get("local_path") or "").replace("\\", "/").lower()
            break
    findings: list[dict[str, Any]] = []
    for report in vuln_dir.rglob("audit-report.json"):
        data = json.loads(report.read_text(encoding="utf-8"))
        repository = data.get("repository") or {}
        report_root = str(repository.get("root") if isinstance(repository, dict) else "").replace("\\", "/").lower()
        if expected_root and report_root == expected_root:
            findings.extend(data.get("findings", []))
    return findings


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python compute_metrics.py <results_dir> [--ground-truth <path>]")
        return 1

    results_dir = Path(sys.argv[1])
    gt_path = None
    allow_provisional = "--allow-provisional" in sys.argv
    if "--ground-truth" in sys.argv:
        idx = sys.argv.index("--ground-truth")
        if idx + 1 < len(sys.argv):
            gt_path = Path(sys.argv[idx + 1])

    all_metrics: dict[str, Any] = {}

    # Fast-20
    fast20_dir = results_dir / "fast-20"
    if fast20_dir.exists():
        all_metrics["fast-20"] = compute_fast20_metrics(fast20_dir)

    # Deep-5
    deep5_dir = results_dir / "deep-5"
    if deep5_dir.exists():
        all_metrics["deep-5"] = compute_deep5_metrics(deep5_dir)

    # Runtime-3
    runtime3_dir = results_dir / "runtime-3"
    if runtime3_dir.exists():
        all_metrics["runtime-3"] = compute_runtime3_metrics(runtime3_dir)

    # Vulnerable-set
    vuln_dir = results_dir / "vulnerable-set"
    if vuln_dir.exists() and gt_path:
        valid, problems = validate_ground_truth_dataset(gt_path)
        if not valid and not allow_provisional:
            all_metrics["vulnerable-set"] = {
                "status": "blocked_provisional_ground_truth",
                "reason": "Formal precision/recall requires verified vulnerable revisions.",
                "problems": problems,
            }
        else:
            ground_truth = load_ground_truth(gt_path)
            all_findings: list[dict[str, Any]] = []
            for entry in ground_truth:
                all_findings.extend(_reports_for_ground_truth(vuln_dir, entry))
            if ground_truth and all_findings:
                metrics = asdict(compute_metrics(ground_truth, all_findings, "vulnerable-set"))
                metrics["status"] = "formal" if valid else "provisional"
                if not valid:
                    metrics["caveat"] = "Provisional metric requested explicitly; do not use for final comparison."
                all_metrics["vulnerable-set"] = metrics

    output_path = results_dir / "metrics-summary.json"
    output_path.write_text(json.dumps(all_metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Metrics written to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
