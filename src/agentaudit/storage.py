from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import contextmanager
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Generator

from agentaudit.models import (
    AgentStep,
    AuditResult,
    BeamSearchResult,
    EvidenceGraph,
    EvidenceLedgerEntry,
    Finding,
    FindingReview,
    IterationRecord,
    ReportPaths,
    RepositoryProfile,
    ScannerResult,
    SourceFile,
    ValidationResult,
)

SCHEMA_VERSION = 1

_CREATE_TABLES_SQL = """
CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audits (
    id          TEXT PRIMARY KEY,
    target_path TEXT NOT NULL,
    mode        TEXT NOT NULL DEFAULT 'standard',
    created_at  TEXT NOT NULL,
    profile_json TEXT NOT NULL,
    summary_json TEXT NOT NULL DEFAULT '{}',
    report_json  TEXT
);

CREATE TABLE IF NOT EXISTS findings (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    finding_id  TEXT NOT NULL,
    title       TEXT NOT NULL,
    category    TEXT NOT NULL,
    severity    TEXT NOT NULL,
    confidence  TEXT NOT NULL,
    file_path   TEXT NOT NULL,
    line        INTEGER NOT NULL,
    snippet     TEXT NOT NULL DEFAULT '',
    evidence    TEXT NOT NULL DEFAULT '',
    recommendation TEXT NOT NULL DEFAULT '',
    scanner     TEXT NOT NULL DEFAULT '',
    metadata_json  TEXT NOT NULL DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS evidence_graphs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    finding_id  TEXT NOT NULL,
    graph_json  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS evidence_ledger (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    entry_json  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS scanner_results (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    result_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reviews (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    finding_id  TEXT NOT NULL,
    review_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS validations (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    finding_id  TEXT NOT NULL,
    validation_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS agent_steps (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    step_json   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS iterations (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    iteration_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS search_results (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    audit_id    TEXT NOT NULL REFERENCES audits(id) ON DELETE CASCADE,
    result_json TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_findings_audit_id ON findings(audit_id);
CREATE INDEX IF NOT EXISTS idx_findings_severity ON findings(severity);
CREATE INDEX IF NOT EXISTS idx_findings_category ON findings(category);
CREATE INDEX IF NOT EXISTS idx_audits_created_at ON audits(created_at);
"""


class AuditStorage:
    """SQLite-backed storage for audit results."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def _connect(self) -> Generator[sqlite3.Connection, None, None]:
        conn = sqlite3.connect(str(self.db_path))
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(_CREATE_TABLES_SQL)
            conn.execute(
                "INSERT OR IGNORE INTO meta (key, value) VALUES (?, ?)",
                ("schema_version", str(SCHEMA_VERSION)),
            )

    # ------------------------------------------------------------------
    # Save
    # ------------------------------------------------------------------

    def save_audit(
        self,
        audit: AuditResult,
        report_paths: ReportPaths | None = None,
    ) -> str:
        audit_id = uuid.uuid4().hex[:12]
        now = datetime.now(timezone.utc).isoformat()
        profile_json = json.dumps(_profile_to_dict(audit.profile), ensure_ascii=False)
        summary = _build_summary(audit.findings, audit.evidence_graphs)
        summary_json = json.dumps(summary, ensure_ascii=False)
        report_dict = _report_paths_to_dict(report_paths) if report_paths else None
        report_json = json.dumps(report_dict, ensure_ascii=False) if report_dict else None

        with self._connect() as conn:
            conn.execute(
                "INSERT INTO audits (id, target_path, mode, created_at, profile_json, summary_json, report_json) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (audit_id, str(audit.profile.root), audit.mode, now, profile_json, summary_json, report_json),
            )
            for finding in audit.findings:
                conn.execute(
                    "INSERT INTO findings (audit_id, finding_id, title, category, severity, confidence, "
                    "file_path, line, snippet, evidence, recommendation, scanner, metadata_json) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (audit_id, finding.finding_id, finding.title, finding.category,
                     finding.severity, finding.confidence, finding.file_path, finding.line,
                     finding.snippet, finding.evidence, finding.recommendation, finding.scanner,
                     json.dumps(finding.metadata, ensure_ascii=False)),
                )
            for graph in audit.evidence_graphs:
                conn.execute(
                    "INSERT INTO evidence_graphs (audit_id, finding_id, graph_json) VALUES (?, ?, ?)",
                    (audit_id, graph.finding_id, json.dumps(graph.to_dict(), ensure_ascii=False)),
                )
            for entry in audit.evidence_ledger:
                conn.execute(
                    "INSERT INTO evidence_ledger (audit_id, entry_json) VALUES (?, ?)",
                    (audit_id, json.dumps(entry.to_dict(), ensure_ascii=False)),
                )
            for result in audit.scanner_results:
                conn.execute(
                    "INSERT INTO scanner_results (audit_id, result_json) VALUES (?, ?)",
                    (audit_id, json.dumps(_scanner_result_to_dict(result), ensure_ascii=False)),
                )
            for review in audit.reviews:
                conn.execute(
                    "INSERT INTO reviews (audit_id, finding_id, review_json) VALUES (?, ?, ?)",
                    (audit_id, review.finding_id, json.dumps(review.to_dict(), ensure_ascii=False)),
                )
            for validation in audit.validations:
                conn.execute(
                    "INSERT INTO validations (audit_id, finding_id, validation_json) VALUES (?, ?, ?)",
                    (audit_id, validation.finding_id, json.dumps(validation.to_dict(), ensure_ascii=False)),
                )
            for step in audit.agent_steps:
                conn.execute(
                    "INSERT INTO agent_steps (audit_id, step_json) VALUES (?, ?)",
                    (audit_id, json.dumps(step.to_dict(), ensure_ascii=False)),
                )
            for iteration in audit.iterations:
                conn.execute(
                    "INSERT INTO iterations (audit_id, iteration_json) VALUES (?, ?)",
                    (audit_id, json.dumps(iteration.to_dict(), ensure_ascii=False)),
                )
            for search_result in audit.search_results:
                conn.execute(
                    "INSERT INTO search_results (audit_id, result_json) VALUES (?, ?)",
                    (audit_id, json.dumps(search_result.to_dict(), ensure_ascii=False)),
                )

        return audit_id

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load_audit(self, audit_id: str) -> AuditResult | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM audits WHERE id = ?", (audit_id,)).fetchone()
            if not row:
                return None
            profile = _dict_to_profile(json.loads(row[4]))
            findings = _rows_to_findings(
                conn.execute("SELECT * FROM findings WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            evidence_graphs = _rows_to_graphs(
                conn.execute("SELECT graph_json FROM evidence_graphs WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            evidence_ledger = _rows_to_ledger(
                conn.execute("SELECT entry_json FROM evidence_ledger WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            scanner_results = _rows_to_scanner_results(
                conn.execute("SELECT result_json FROM scanner_results WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            reviews = _rows_to_reviews(
                conn.execute("SELECT review_json FROM reviews WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            validations = _rows_to_validations(
                conn.execute("SELECT validation_json FROM validations WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            agent_steps = _rows_to_steps(
                conn.execute("SELECT step_json FROM agent_steps WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            iterations = _rows_to_iterations(
                conn.execute("SELECT iteration_json FROM iterations WHERE audit_id = ?", (audit_id,)).fetchall()
            )
            search_results = _rows_to_search_results(
                conn.execute("SELECT result_json FROM search_results WHERE audit_id = ?", (audit_id,)).fetchall()
            )

        return AuditResult(
            profile=profile,
            findings=findings,
            scanner_results=scanner_results,
            reviews=reviews,
            validations=validations,
            evidence_graphs=evidence_graphs,
            evidence_ledger=evidence_ledger,
            agent_steps=agent_steps,
            mode=row[2],
            iterations=iterations,
            search_results=search_results,
        )

    # ------------------------------------------------------------------
    # List
    # ------------------------------------------------------------------

    def list_audits(self, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, target_path, mode, created_at, summary_json FROM audits "
                "ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        results: list[dict[str, Any]] = []
        for row in rows:
            summary = json.loads(row[4]) if row[4] else {}
            results.append({
                "id": row[0],
                "target": row[1],
                "mode": row[2],
                "created_at": row[3],
                "findings_count": summary.get("total", 0),
                "critical": summary.get("critical", 0),
                "high": summary.get("high", 0),
                "medium": summary.get("medium", 0),
                "low": summary.get("low", 0),
                "info": summary.get("info", 0),
                "confirmed": summary.get("confirmed", 0),
                "needs_verification": summary.get("needs_verification", 0),
                "rejected": summary.get("rejected", 0),
            })
        return results

    # ------------------------------------------------------------------
    # Query findings
    # ------------------------------------------------------------------

    def query_findings(
        self,
        severity: str | None = None,
        category: str | None = None,
        audit_id: str | None = None,
        limit: int = 200,
    ) -> list[Finding]:
        conditions: list[str] = []
        params: list[Any] = []
        if audit_id:
            conditions.append("audit_id = ?")
            params.append(audit_id)
        if severity:
            conditions.append("severity = ?")
            params.append(severity)
        if category:
            conditions.append("category = ?")
            params.append(category)
        where = " AND ".join(conditions) if conditions else "1=1"
        params.append(limit)
        with self._connect() as conn:
            rows = conn.execute(
                f"SELECT * FROM findings WHERE {where} ORDER BY rowid DESC LIMIT ?",
                params,
            ).fetchall()
        return _rows_to_findings(rows)

    # ------------------------------------------------------------------
    # Delete
    # ------------------------------------------------------------------

    def delete_audit(self, audit_id: str) -> bool:
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM audits WHERE id = ?", (audit_id,))
            return cursor.rowcount > 0

    # ------------------------------------------------------------------
    # Export
    # ------------------------------------------------------------------

    def export_json(self, audit_id: str) -> dict[str, Any] | None:
        audit = self.load_audit(audit_id)
        if audit is None:
            return None
        return {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "mode": audit.mode,
            "repository": _profile_to_dict(audit.profile),
            "scanner_runs": [r.to_status_dict() for r in audit.scanner_results],
            "agent_steps": [s.to_dict() for s in audit.agent_steps],
            "summary": _build_summary(audit.findings, audit.evidence_graphs),
            "findings": [f.to_dict() for f in audit.findings],
            "reviews": [r.to_dict() for r in audit.reviews],
            "validations": [v.to_dict() for v in audit.validations],
            "evidence_graphs": [g.to_dict() for g in audit.evidence_graphs],
            "evidence_ledger": [e.to_dict() for e in audit.evidence_ledger],
            "iterations": [i.to_dict() for i in audit.iterations],
            "search_results": [s.to_dict() for s in audit.search_results],
        }


# ======================================================================
# Helper functions
# ======================================================================

def _build_summary(findings: list[Finding], evidence_graphs: list[EvidenceGraph]) -> dict[str, int]:
    summary: dict[str, int] = {
        "total": len(findings),
        "critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0,
        "confirmed": 0, "needs_verification": 0, "rejected": 0,
    }
    for f in findings:
        key = f.severity.lower()
        summary[key] = summary.get(key, 0) + 1
    for g in evidence_graphs:
        if g.decision == "Confirmed":
            summary["confirmed"] += 1
        elif g.decision == "Needs Verification":
            summary["needs_verification"] += 1
        elif g.decision == "Rejected":
            summary["rejected"] += 1
    return summary


def _profile_to_dict(profile: RepositoryProfile) -> dict[str, Any]:
    return {
        "root": str(profile.root),
        "languages": profile.languages,
        "frameworks": profile.frameworks,
        "dependency_files": profile.dependency_files,
        "source_files": [
            {
                "path": str(source_file.path),
                "relative_path": source_file.relative_path,
                "language": source_file.language,
                "size_bytes": source_file.size_bytes,
            }
            for source_file in profile.source_files
        ],
        "source_file_count": len(profile.source_files),
        "entry_points": profile.entry_points,
        "symbols": profile.symbols,
        "symbols_count": len(profile.symbols),
        "data_flows": profile.data_flows,
        "runtime": profile.runtime,
    }


def _dict_to_profile(data: dict[str, Any]) -> RepositoryProfile:
    root = Path(data.get("root", "/tmp"))
    source_files = []
    for item in data.get("source_files", []):
        if not isinstance(item, dict):
            continue
        source_files.append(
            SourceFile(
                path=Path(item.get("path") or root / str(item.get("relative_path", ""))),
                relative_path=str(item.get("relative_path", "")),
                language=str(item.get("language", "Unknown")),
                size_bytes=int(item.get("size_bytes", 0) or 0),
            )
        )
    if not source_files and data.get("source_file_count", 0):
        source_files = [
            SourceFile(
                path=root,
                relative_path="",
                language=list(data.get("languages", {}).keys())[0] if data.get("languages") else "Unknown",
                size_bytes=0,
            )
        ]
    return RepositoryProfile(
        root=root,
        languages=data.get("languages", {}),
        dependency_files=data.get("dependency_files", []),
        source_files=source_files,
        frameworks=data.get("frameworks", []),
        entry_points=data.get("entry_points", []),
        symbols=data.get("symbols", []),
        data_flows=data.get("data_flows", []),
        runtime=data.get("runtime", {}),
    )


def _report_paths_to_dict(paths: ReportPaths) -> dict[str, str | None]:
    return {
        "json_path": str(paths.json_path),
        "markdown_path": str(paths.markdown_path),
        "html_path": str(paths.html_path),
        "pdf_path": str(paths.pdf_path) if paths.pdf_path else None,
        "sarif_path": str(paths.sarif_path) if paths.sarif_path else None,
    }


def _rows_to_findings(rows: list[tuple[Any, ...]]) -> list[Finding]:
    results: list[Finding] = []
    for row in rows:
        # Columns: id, audit_id, finding_id, title, category, severity, confidence,
        #          file_path, line, snippet, evidence, recommendation, scanner, metadata_json
        metadata = {}
        if len(row) > 13 and row[13]:
            try:
                metadata = json.loads(row[13])
            except (json.JSONDecodeError, TypeError):
                pass
        results.append(Finding(
            finding_id=row[2],
            title=row[3],
            category=row[4],
            severity=row[5],
            confidence=row[6],
            file_path=row[7],
            line=row[8],
            snippet=row[9] or "",
            evidence=row[10] or "",
            recommendation=row[11] or "",
            scanner=row[12] or "",
            metadata=metadata,
        ))
    return results


def _rows_to_graphs(rows: list[tuple[Any, ...]]) -> list[EvidenceGraph]:
    from agentaudit.models import EvidenceNode
    results: list[EvidenceGraph] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            nodes = [EvidenceNode(**n) for n in data.get("nodes", [])]
            edges = [(e.get("from", ""), e.get("to", "")) for e in data.get("edges", [])]
            results.append(EvidenceGraph(
                finding_id=data["finding_id"],
                vulnerability_type=data.get("vulnerability_type", ""),
                nodes=nodes,
                edges=edges,
                decision=data["decision"],
                coverage=data["coverage"],
                missing_nodes=data.get("missing_nodes", []),
            ))
        except Exception:
            continue
    return results


def _rows_to_ledger(rows: list[tuple[Any, ...]]) -> list[EvidenceLedgerEntry]:
    results: list[EvidenceLedgerEntry] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            results.append(EvidenceLedgerEntry(**data))
        except Exception:
            continue
    return results


def _rows_to_scanner_results(rows: list[tuple[Any, ...]]) -> list[ScannerResult]:
    results: list[ScannerResult] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            findings = [Finding(**item) for item in data.get("findings", []) if isinstance(item, dict)]
            results.append(ScannerResult(
                name=data.get("name", "unknown"),
                status=data.get("status", "unknown"),
                message=data.get("message", ""),
                findings=findings,
                duration_seconds=data.get("duration_seconds", 0.0),
                artifacts=[str(item) for item in data.get("artifacts", [])],
            ))
        except Exception:
            continue
    return results


def _scanner_result_to_dict(result: ScannerResult) -> dict[str, Any]:
    data = result.to_status_dict()
    data["findings"] = [finding.to_dict() for finding in result.findings]
    data["artifacts"] = result.artifacts
    return data


def _rows_to_reviews(rows: list[tuple[Any, ...]]) -> list[FindingReview]:
    results: list[FindingReview] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            results.append(FindingReview(**data))
        except Exception:
            continue
    return results


def _rows_to_validations(rows: list[tuple[Any, ...]]) -> list[ValidationResult]:
    results: list[ValidationResult] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            results.append(ValidationResult(**data))
        except Exception:
            continue
    return results


def _rows_to_steps(rows: list[tuple[Any, ...]]) -> list[AgentStep]:
    results: list[AgentStep] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            results.append(AgentStep(**data))
        except Exception:
            continue
    return results


def _rows_to_iterations(rows: list[tuple[Any, ...]]) -> list[IterationRecord]:
    results: list[IterationRecord] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            results.append(IterationRecord(**data))
        except Exception:
            continue
    return results


def _rows_to_search_results(rows: list[tuple[Any, ...]]) -> list[BeamSearchResult]:
    from agentaudit.models import VerificationAction
    results: list[BeamSearchResult] = []
    for row in rows:
        try:
            data = json.loads(row[0] if len(row) == 1 else row[-1])
            best_path = [VerificationAction(**a) for a in data.get("best_path", [])]
            results.append(BeamSearchResult(
                finding_id=data["finding_id"],
                converged=data.get("converged", False),
                best_path=best_path,
                best_reward=data.get("best_reward", 0.0),
                best_coverage=data.get("best_coverage", 0.0),
                best_decision=data.get("best_decision", ""),
                iterations=data.get("iterations", 0),
            ))
        except Exception:
            continue
    return results
