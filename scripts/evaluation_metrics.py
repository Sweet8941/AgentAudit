"""Compute evaluation metrics from batch results against known CVEs.

Supports two modes:
1. Ground-truth mode: Uses datasets/ground_truth.json for proper TP/FP/FN matching
2. Category-estimation mode: Fallback when ground truth is unavailable (prints WARNING)
"""
import json
import sys
from pathlib import Path
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ProjectMetrics:
    name: str
    total_findings: int = 0
    critical: int = 0
    high: int = 0
    medium: int = 0
    low: int = 0
    info: int = 0
    categories: dict[str, int] = field(default_factory=dict)
    evidence_coverage: float = 0.0
    confirmed: int = 0
    likely_confirmed: int = 0
    needs_verification: int = 0
    needs_review: int = 0
    rejected: int = 0
    reviews: int = 0
    validations: int = 0
    scanner_statuses: dict[str, str] = field(default_factory=dict)


# Legacy category-based estimation (INACCURATE, use ground_truth.json instead)
KNOWN_VULNS = {
    "flask-main": {
        "expected_categories": {"XSS", "Unsafe Evaluation", "Path Traversal", "Command Injection", "Secret Exposure"},
        "known_cwes": {79, 94, 22, 78, 798},
    },
    "django-main": {
        "expected_categories": {"XSS", "SQL Injection", "CSRF", "Secret Exposure"},
        "known_cwes": {79, 89, 352, 798},
    },
    "maccms10-master": {
        "expected_categories": {"SQL Injection", "XSS", "Remote Code Execution", "Command Injection", "Path Traversal"},
        "known_cwes": {89, 79, 94, 78, 22},
    },
    "wordpress-develop-trunk": {
        "expected_categories": {"XSS", "SQL Injection", "CSRF", "Path Traversal", "Insecure Deserialization"},
        "known_cwes": {79, 89, 352, 22, 502},
    },
    "openvpn-master": {
        "expected_categories": {"Path Traversal", "Buffer Overflow", "Command Injection"},
        "known_cwes": {22, 120, 78},
    },
    "curl-master": {
        "expected_categories": {"Buffer Overflow", "SSRF", "Path Traversal", "Authentication Bypass"},
        "known_cwes": {120, 918, 22, 287},
    },
    "openssl-master": {
        "expected_categories": {"Buffer Overflow", "Weak Cryptography", "Integer Overflow"},
        "known_cwes": {120, 327, 190},
    },
    "struts-main": {
        "expected_categories": {"Remote Code Execution", "Insecure Deserialization", "XSS"},
        "known_cwes": {94, 502, 79},
    },
    "express-master": {
        "expected_categories": {"XSS", "Open Redirect", "Path Traversal"},
        "known_cwes": {79, 601, 22},
    },
    "ansible-devel": {
        "expected_categories": {"Command Injection", "Path Traversal", "Secret Exposure"},
        "known_cwes": {78, 22, 798},
    },
}


def compute_metrics(batch_result: dict[str, Any]) -> list[ProjectMetrics]:
    metrics = []
    for target in batch_result.get("target_results", []):
        m = ProjectMetrics(name=target["name"])
        m.total_findings = target.get("findings", 0)
        severity = target.get("severity_counts", {})
        m.critical = severity.get("Critical", 0)
        m.high = severity.get("High", 0)
        m.medium = severity.get("Medium", 0)
        m.low = severity.get("Low", 0)
        m.info = severity.get("Info", 0)
        m.reviews = target.get("reviews", 0)
        m.validations = target.get("validations", 0)
        m.scanner_statuses = target.get("scanner_statuses", {})
        metrics.append(m)
    return metrics


def compute_tp_fp_fn_from_ground_truth(
    report_path: Path,
    ground_truth_path: Path,
) -> dict[str, Any]:
    """Compute TP/FP/FN using proper ground truth matching."""
    from ground_truth_matcher import load_ground_truth, compute_evaluation

    if not ground_truth_path.exists():
        print(f"WARNING: Ground truth file not found at {ground_truth_path}")
        print("Falling back to category-based estimation (INACCURATE).")
        return None

    report = json.loads(report_path.read_text(encoding="utf-8"))
    gt = load_ground_truth(ground_truth_path)
    findings = report.get("findings", [])

    # Determine project name from report
    profile = report.get("profile", {})
    root = str(profile.get("root", ""))
    project_name = ""
    for name in KNOWN_VULNS:
        if name in root:
            project_name = name
            break

    result = compute_evaluation(findings, gt, project_name)
    return {
        "true_positives": result.true_positives,
        "false_positives": result.false_positives,
        "false_negatives": result.false_negatives,
        "precision": result.precision,
        "recall": result.recall,
        "f1_score": result.f1_score,
        "precision_at_5": result.precision_at_5,
        "precision_at_10": result.precision_at_10,
        "precision_at_20": result.precision_at_20,
        "high_severity_recall": result.high_severity_recall,
        "verification_rate": result.verification_rate,
        "method": "ground_truth",
    }


def compute_tp_fp_fn_legacy(metrics: list[ProjectMetrics], known: dict) -> dict[str, Any]:
    """Legacy category-based TP/FP/FN estimation.

    WARNING: This method is INACCURATE. It estimates TP as min(findings, expected_categories),
    which does not represent real vulnerability matching. Use ground_truth.json instead.
    """
    print("WARNING: Using category-based estimation. Results are NOT real Precision/Recall.")
    print("         Create datasets/ground_truth.json and use --ground-truth for accurate metrics.")

    total_tp = 0
    total_fp = 0
    total_fn = 0
    total_findings = 0

    for m in metrics:
        known_info = known.get(m.name, {})
        expected_cats = known_info.get("expected_categories", set())
        total_findings += m.total_findings

        if expected_cats:
            tp = min(m.total_findings, len(expected_cats))
            fn = max(0, len(expected_cats) - m.total_findings)
            fp = max(0, m.total_findings - len(expected_cats))
        else:
            tp = m.total_findings
            fn = 0
            fp = 0

        total_tp += tp
        total_fp += fp
        total_fn += fn

    precision = total_tp / (total_tp + total_fp) if (total_tp + total_fp) > 0 else 0.0
    recall = total_tp / (total_tp + total_fn) if (total_tp + total_fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0

    return {
        "true_positives": total_tp,
        "false_positives": total_fp,
        "false_negatives": total_fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "total_findings": total_findings,
        "method": "category_estimation_INACCURATE",
    }


def compute_tp_fp_fn(metrics: list[ProjectMetrics], known: dict) -> dict[str, Any]:
    """Compute TP/FP/FN, preferring ground truth if available."""
    gt_path = Path(__file__).resolve().parents[1] / "datasets" / "ground_truth.json"
    if gt_path.exists():
        # Find report path from metrics context
        for candidate in [
            Path("reports/gap7-batch-test/batch-report.json"),
            Path("experiments/results/fast-20/summary.json"),
        ]:
            if candidate.exists():
                result = compute_tp_fp_fn_from_ground_truth(candidate, gt_path)
                if result:
                    return result

    return compute_tp_fp_fn_legacy(metrics, known)


def main():
    import argparse as _argparse
    parser = _argparse.ArgumentParser(description="Compute evaluation metrics")
    parser.add_argument("report", nargs="?", default=None, help="Path to batch-report.json")
    parser.add_argument("--ground-truth", default=None, help="Path to ground_truth.json")
    args = parser.parse_args()

    report_path = Path(args.report) if args.report else Path("reports/gap7-batch-test/batch-report.json")
    if not report_path.exists():
        print(f"Report not found: {report_path}")
        return 1

    batch = json.loads(report_path.read_text(encoding="utf-8"))
    metrics = compute_metrics(batch)

    # Try ground truth first
    gt_path = Path(args.ground_truth) if args.ground_truth else (
        Path(__file__).resolve().parents[1] / "datasets" / "ground_truth.json"
    )

    eval_result = None
    if gt_path.exists():
        eval_result = compute_tp_fp_fn_from_ground_truth(report_path, gt_path)

    if eval_result is None:
        eval_result = compute_tp_fp_fn_legacy(metrics, KNOWN_VULNS)

    print("=" * 60)
    print("AgentAudit-LookSec Evaluation Report")
    print("=" * 60)
    print(f"Method: {eval_result.get('method', 'unknown')}")
    print(f"\nTotal targets: {batch.get('total_targets', 0)}")
    print(f"Scanned: {batch.get('scanned_targets', 0)}")
    print(f"Failed: {batch.get('failed_targets', 0)}")
    print(f"Total findings: {batch.get('total_findings', 0)}")

    print(f"\n--- Per-Target Results ---")
    for m in metrics:
        print(f"  {m.name}: {m.total_findings} findings (C={m.critical} H={m.high} M={m.medium} L={m.low})")

    print(f"\n--- Evaluation Metrics ---")
    print(f"  Method:          {eval_result.get('method', 'unknown')}")
    print(f"  True Positives:  {eval_result['true_positives']}")
    print(f"  False Positives: {eval_result['false_positives']}")
    print(f"  False Negatives: {eval_result['false_negatives']}")
    print(f"  Precision:       {eval_result['precision']:.4f}")
    print(f"  Recall:          {eval_result['recall']:.4f}")
    print(f"  F1 Score:        {eval_result['f1_score']:.4f}")

    if "precision_at_5" in eval_result:
        print(f"  Precision@5:     {eval_result['precision_at_5']:.4f}")
        print(f"  Precision@10:    {eval_result['precision_at_10']:.4f}")
        print(f"  Precision@20:    {eval_result['precision_at_20']:.4f}")
    if "high_severity_recall" in eval_result:
        print(f"  High-Sev Recall: {eval_result['high_severity_recall']:.4f}")
    if "verification_rate" in eval_result:
        print(f"  Verification:    {eval_result['verification_rate']:.4f}")

    severity = batch.get("severity_counts", {})
    print(f"\n--- Severity Distribution ---")
    for sev in ["Critical", "High", "Medium", "Low", "Info"]:
        print(f"  {sev}: {severity.get(sev, 0)}")

    out_path = report_path.parent / "evaluation_metrics.json"
    out_path.write_text(json.dumps(eval_result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nMetrics saved to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
