from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agentaudit.models import AuditResult, FindingReview


def project_fingerprint(root: Path) -> str:
    return hashlib.sha256(str(root.resolve()).encode()).hexdigest()[:16]


def write_audit_memory(audit: AuditResult, memory_dir: Path | None = None) -> Path | None:
    if memory_dir is None:
        memory_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "memory"
    memory_dir.mkdir(parents=True, exist_ok=True)

    fp = project_fingerprint(audit.profile.root)
    review_by_id = {r.finding_id: r for r in audit.reviews}

    confirmed: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    pending: list[dict[str, Any]] = []

    for finding in audit.findings:
        entry = {
            "finding_id": finding.finding_id,
            "category": finding.category,
            "severity": finding.severity,
            "file_path": finding.file_path,
            "line": finding.line,
            "title": finding.title,
        }
        review = review_by_id.get(finding.finding_id)
        verdict = review.verdict if review else "needs_manual_review"
        if verdict == "likely_true_positive":
            confirmed.append(entry)
        elif verdict == "false_positive":
            rejected.append(entry)
        else:
            pending.append(entry)

    evidence_summary: list[dict[str, Any]] = []
    for graph in audit.evidence_graphs:
        key_nodes = [n.label for n in graph.nodes if n.status == "Supported"][:5]
        evidence_summary.append({
            "finding_id": graph.finding_id,
            "decision": graph.decision,
            "coverage": round(graph.coverage, 3),
            "key_nodes": key_nodes,
        })

    fix_suggestions: list[dict[str, Any]] = []
    for finding in audit.findings:
        if finding.recommendation:
            fix_suggestions.append({
                "finding_id": finding.finding_id,
                "recommendation": finding.recommendation,
            })

    memory_data = {
        "project_fingerprint": fp,
        "project_root": str(audit.profile.root),
        "scan_timestamp": datetime.now(timezone.utc).isoformat(),
        "mode": audit.mode,
        "languages": audit.profile.languages,
        "frameworks": audit.profile.frameworks,
        "source_file_count": len(audit.profile.source_files),
        "confirmed_findings": confirmed,
        "rejected_findings": rejected,
        "pending_findings": pending,
        "evidence_summary": evidence_summary,
        "fix_suggestions": fix_suggestions,
        "llm_budget_summary": audit.llm_budget,
        "transition_log": audit.transition_log,
    }

    path = memory_dir / f"{fp}.json"
    path.write_text(json.dumps(memory_data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def query_audit_memory(project_root: Path, memory_dir: Path | None = None) -> list[dict[str, Any]]:
    if memory_dir is None:
        memory_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "memory"
    if not memory_dir.is_dir():
        return []

    fp = project_fingerprint(project_root)
    hits: list[dict[str, Any]] = []

    for path in sorted(memory_dir.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue

        if data.get("project_fingerprint") == fp:
            hits.append(data)
        elif data.get("project_root") == str(project_root):
            hits.append(data)

    return hits


def rebuild_faiss_index_if_available(data_dir: Path | None = None) -> bool:
    if data_dir is None:
        data_dir = Path(__file__).resolve().parents[2] / "data" / "knowledge"

    try:
        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available
        from agentaudit.knowledge.parsers import load_all_knowledge
        from agentaudit.knowledge.chunker import chunk_documents
    except ImportError:
        return False

    if not is_available():
        return False

    docs = load_all_knowledge(data_dir)
    if not docs:
        return False

    chunks = chunk_documents(docs)
    if not chunks:
        return False

    index_dir = data_dir / "index"
    try:
        FaissRetriever.build(chunks, index_dir)
        return True
    except Exception:
        return False
