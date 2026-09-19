"""Ground truth matching for AgentAudit evaluation.

Matches system findings against known vulnerability ground truth entries
to compute proper TP/FP/FN and derive Precision/Recall/F1 metrics.

Usage:
    python scripts/ground_truth_matcher.py --report path/to/audit-report.json --ground-truth datasets/ground_truth.json
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class GroundTruthEntry:
    id: str
    project: str
    cve_id: str
    cwe: int
    category: str
    severity: str
    file_path_pattern: str
    line_approximate: int
    description: str
    vulnerable_version: str
    fix_version: str
    dynamically_verifiable: bool


@dataclass
class MatchResult:
    finding_id: str
    ground_truth_id: str
    match_type: str  # "exact", "category", "cwe_only"
    confidence: float


@dataclass
class EvaluationResult:
    true_positives: int = 0
    false_positives: int = 0
    false_negatives: int = 0
    precision: float = 0.0
    recall: float = 0.0
    f1_score: float = 0.0
    precision_at_5: float = 0.0
    precision_at_10: float = 0.0
    precision_at_20: float = 0.0
    high_severity_recall: float = 0.0
    verification_rate: float = 0.0
    matches: list[MatchResult] = field(default_factory=list)
    unmatched_findings: list[str] = field(default_factory=list)
    unmatched_ground_truth: list[str] = field(default_factory=list)


def load_ground_truth(path: Path) -> list[GroundTruthEntry]:
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = []
    for e in data.get("entries", []):
        entries.append(GroundTruthEntry(
            id=e["id"],
            project=e["project"],
            cve_id=e.get("cve_id", ""),
            cwe=int(e.get("cwe", 0)),
            category=e["category"],
            severity=e["severity"],
            file_path_pattern=e.get("file_path_pattern", ""),
            line_approximate=int(e.get("line_approximate", 0)),
            description=e["description"],
            vulnerable_version=e.get("vulnerable_version", ""),
            fix_version=e.get("fix_version", ""),
            dynamically_verifiable=bool(e.get("dynamically_verifiable", False)),
        ))
    return entries


def match_finding_to_ground_truth(
    finding: dict[str, Any],
    ground_truth_entries: list[GroundTruthEntry],
    project_name: str = "",
    line_tolerance: int = 10,
) -> list[dict[str, Any]]:
    """Match a system finding to ground truth entries.

    Matching priority:
    1. Exact: same project + same CWE + file_path overlaps + line within tolerance
    2. Category: same project + same category + file_path overlaps
    3. CWE-only: same project + same CWE (different file)
    """
    matches = []
    finding_category = finding.get("category", "").lower()
    finding_file = finding.get("file_path", "").lower()
    finding_line = int(finding.get("line", 0))
    finding_cwe_ids = finding.get("metadata", {}).get("cwe_ids", [])
    if not finding_cwe_ids:
        finding_cwe_ids = _extract_cwe_from_finding(finding)

    for gt in ground_truth_entries:
        if project_name and gt.project != project_name:
            continue

        gt_category = gt.category.lower()
        gt_file = gt.file_path_pattern.lower()

        # Exact match: CWE + file overlap + line proximity
        if finding_cwe_ids and gt.cwe in finding_cwe_ids:
            if gt_file and finding_file and gt_file in finding_file:
                if gt.line_approximate > 0 and finding_line > 0:
                    if abs(finding_line - gt.line_approximate) <= line_tolerance:
                        matches.append({"gt_id": gt.id, "type": "exact", "confidence": 1.0})
                        continue
                # Same CWE and file but no line info
                matches.append({"gt_id": gt.id, "type": "exact", "confidence": 0.8})
                continue

        # Category match: same category + file overlap
        if finding_category and gt_category:
            cat_match = (
                finding_category == gt_category
                or finding_category in gt_category
                or gt_category in finding_category
            )
            if cat_match:
                if gt_file and finding_file and gt_file in finding_file:
                    matches.append({"gt_id": gt.id, "type": "category", "confidence": 0.7})
                    continue
                # Same category, different file
                matches.append({"gt_id": gt.id, "type": "category", "confidence": 0.4})
                continue

        # CWE-only match
        if finding_cwe_ids and gt.cwe in finding_cwe_ids:
            matches.append({"gt_id": gt.id, "type": "cwe_only", "confidence": 0.3})
            continue

    return matches


def _extract_cwe_from_finding(finding: dict[str, Any]) -> list[int]:
    """Try to extract CWE IDs from finding metadata or evidence."""
    cwe_ids = []
    metadata = finding.get("metadata", {})
    # Check semgrep metadata
    semgrep_meta = metadata.get("semgrep_metadata", {})
    cwe_str = semgrep_meta.get("cwe", "")
    if isinstance(cwe_str, str):
        import re
        for m in re.findall(r'CWE-(\d+)', cwe_str):
            cwe_ids.append(int(m))
    # Check check_id for CWE patterns
    check_id = metadata.get("check_id", "")
    if isinstance(check_id, str):
        import re
        for m in re.findall(r'CWE-(\d+)', check_id):
            cwe_ids.append(int(m))
    return cwe_ids


def compute_evaluation(
    findings: list[dict[str, Any]],
    ground_truth: list[GroundTruthEntry],
    project_name: str = "",
    line_tolerance: int = 10,
) -> EvaluationResult:
    """Compute TP/FP/FN and derived metrics."""
    matched_gt = set()
    tp = 0
    fp = 0
    matches = []
    unmatched_findings = []

    for finding in findings:
        finding_matches = match_finding_to_ground_truth(
            finding, ground_truth, project_name, line_tolerance
        )
        # Keep best match
        best = None
        for m in finding_matches:
            if m["gt_id"] in matched_gt:
                continue
            if best is None or m["confidence"] > best["confidence"]:
                best = m

        if best and best["confidence"] >= 0.4:
            tp += 1
            matched_gt.add(best["gt_id"])
            matches.append(MatchResult(
                finding_id=finding.get("finding_id", ""),
                ground_truth_id=best["gt_id"],
                match_type=best["type"],
                confidence=best["confidence"],
            ))
        else:
            fp += 1
            unmatched_findings.append(finding.get("finding_id", ""))

    fn = 0
    unmatched_gt = []
    for gt in ground_truth:
        if project_name and gt.project != project_name:
            continue
        if gt.id not in matched_gt:
            fn += 1
            unmatched_gt.append(gt.id)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0

    # Precision@K
    def precision_at_k(k: int) -> float:
        if len(findings) < k:
            k = len(findings)
        if k == 0:
            return 0.0
        tp_k = 0
        used_gt = set()
        for f in findings[:k]:
            f_matches = match_finding_to_ground_truth(f, ground_truth, project_name, line_tolerance)
            for m in f_matches:
                if m["gt_id"] not in used_gt and m["confidence"] >= 0.4:
                    tp_k += 1
                    used_gt.add(m["gt_id"])
                    break
        return tp_k / k

    # High-severity recall
    high_sev_gt = [gt for gt in ground_truth if gt.severity in ("Critical", "High")
                   and (not project_name or gt.project == project_name)]
    high_sev_matched = sum(1 for gt_id in matched_gt
                          if any(gt.id == gt_id and gt.severity in ("Critical", "High")
                                 for gt in ground_truth))
    high_sev_fn = len(high_sev_gt) - high_sev_matched
    high_sev_recall = high_sev_matched / (high_sev_matched + high_sev_fn) if (high_sev_matched + high_sev_fn) > 0 else 0.0

    # Verification rate
    verified_count = sum(1 for f in findings
                        if f.get("metadata", {}).get("decision") in ("Verified", "Confirmed"))
    verification_rate = verified_count / len(findings) if findings else 0.0

    return EvaluationResult(
        true_positives=tp,
        false_positives=fp,
        false_negatives=fn,
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1_score=round(f1, 4),
        precision_at_5=round(precision_at_k(5), 4),
        precision_at_10=round(precision_at_k(10), 4),
        precision_at_20=round(precision_at_k(20), 4),
        high_severity_recall=round(high_sev_recall, 4),
        verification_rate=round(verification_rate, 4),
        matches=matches,
        unmatched_findings=unmatched_findings,
        unmatched_ground_truth=unmatched_gt,
    )


def main() -> int:
    parser = __import__("argparse").ArgumentParser(description="Match findings against ground truth")
    parser.add_argument("--report", required=True, help="Path to audit-report.json")
    parser.add_argument("--ground-truth", required=True, help="Path to ground_truth.json")
    parser.add_argument("--project", default="", help="Project name filter")
    parser.add_argument("--line-tolerance", type=int, default=10, help="Line number tolerance for matching")
    args = parser.parse_args()

    report = json.loads(Path(args.report).read_text(encoding="utf-8"))
    gt = load_ground_truth(Path(args.ground_truth))

    findings = report.get("findings", [])
    result = compute_evaluation(findings, gt, args.project, args.line_tolerance)

    print("=" * 60)
    print("Ground Truth Evaluation")
    print("=" * 60)
    print(f"Findings: {len(findings)}")
    print(f"Ground truth entries: {len(gt)}")
    print(f"\nTP={result.true_positives}  FP={result.false_positives}  FN={result.false_negatives}")
    print(f"Precision:       {result.precision:.4f}")
    print(f"Recall:          {result.recall:.4f}")
    print(f"F1 Score:        {result.f1_score:.4f}")
    print(f"Precision@5:     {result.precision_at_5:.4f}")
    print(f"Precision@10:    {result.precision_at_10:.4f}")
    print(f"Precision@20:    {result.precision_at_20:.4f}")
    print(f"High-Sev Recall: {result.high_severity_recall:.4f}")
    print(f"Verification:    {result.verification_rate:.4f}")

    out_path = Path(args.report).parent / "ground_truth_evaluation.json"
    out_path.write_text(json.dumps({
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
        "matches": [{"finding_id": m.finding_id, "gt_id": m.ground_truth_id,
                      "type": m.match_type, "confidence": m.confidence} for m in result.matches],
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
