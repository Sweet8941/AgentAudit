from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .html_report import render_html_report
from .models import (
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
    ValidationResult,
)


def write_audit_result(audit: AuditResult, output_dir: Path) -> ReportPaths:
    return write_reports(
        profile=audit.profile,
        findings=audit.findings,
        output_dir=output_dir,
        scanner_results=audit.scanner_results,
        reviews=audit.reviews,
        validations=audit.validations,
        evidence_graphs=audit.evidence_graphs,
        evidence_ledger=audit.evidence_ledger,
        agent_steps=audit.agent_steps,
        mode=audit.mode,
        iterations=audit.iterations,
        search_results=audit.search_results,
        filtering_stats=audit.filtering_stats,
        llm_budget=audit.llm_budget,
        transition_log=audit.transition_log,
        memory_hits=audit.memory_hits,
    )


def write_reports(
    profile: RepositoryProfile,
    findings: list[Finding],
    output_dir: Path,
    scanner_results: list[ScannerResult] | None = None,
    reviews: list[FindingReview] | None = None,
    validations: list[ValidationResult] | None = None,
    evidence_graphs: list[EvidenceGraph] | None = None,
    evidence_ledger: list[EvidenceLedgerEntry] | None = None,
    agent_steps: list[AgentStep] | None = None,
    mode: str = "standard",
    iterations: list[IterationRecord] | None = None,
    search_results: list[BeamSearchResult] | None = None,
    filtering_stats: dict[str, int] | None = None,
    llm_budget: dict[str, Any] | None = None,
    transition_log: list[dict[str, Any]] | None = None,
    memory_hits: list[dict[str, Any]] | None = None,
) -> ReportPaths:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "audit-report.json"
    markdown_path = output_dir / "audit-report.md"
    html_path = output_dir / "audit-report.html"

    scanner_results = scanner_results or []
    reviews = reviews or []
    validations = validations or []
    evidence_graphs = evidence_graphs or []
    evidence_ledger = evidence_ledger or []
    agent_steps = agent_steps or []
    iterations = iterations or []
    search_results = search_results or []

    report_data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": mode,
        "repository": {
            "root": str(profile.root),
            "languages": profile.languages,
            "frameworks": profile.frameworks,
            "dependency_files": profile.dependency_files,
            "source_file_count": len(profile.source_files),
            "entry_points": profile.entry_points,
            "symbols_count": len(profile.symbols),
            "runtime": profile.runtime,
        },
        "scanner_runs": [result.to_status_dict() for result in scanner_results],
        "agent_steps": [step.to_dict() for step in agent_steps],
        "summary": _build_summary(findings, evidence_graphs),
        "findings": [finding.to_dict() for finding in findings],
        "reviews": [review.to_dict() for review in reviews],
        "validations": [validation.to_dict() for validation in validations],
        "evidence_graphs": [graph.to_dict() for graph in evidence_graphs],
        "evidence_ledger": [entry.to_dict() for entry in evidence_ledger],
        "iterations": [iter_record.to_dict() for iter_record in iterations],
        "search_results": [result.to_dict() for result in search_results],
        "filtering_stats": filtering_stats or {},
        "llm_budget": llm_budget or {},
        "transition_log": transition_log or [],
        "memory_hits": memory_hits or [],
    }

    json_path.write_text(json.dumps(report_data, ensure_ascii=False, indent=2), encoding="utf-8")
    markdown_path.write_text(
        _render_markdown(
            profile=profile,
            findings=findings,
            scanner_results=scanner_results,
            reviews=reviews,
            validations=validations,
            evidence_graphs=evidence_graphs,
            evidence_ledger=evidence_ledger,
            agent_steps=agent_steps,
            mode=mode,
            filtering_stats=filtering_stats or {},
            llm_budget=llm_budget or {},
            iterations=iterations,
            search_results=search_results,
        ),
        encoding="utf-8",
    )
    html_path.write_text(render_html_report(report_data), encoding="utf-8")

    audit_result = AuditResult(
        profile=profile,
        findings=findings,
        scanner_results=scanner_results,
        reviews=reviews,
        validations=validations,
        evidence_graphs=evidence_graphs,
        evidence_ledger=evidence_ledger,
        agent_steps=agent_steps,
        mode=mode,
        iterations=iterations,
        search_results=search_results,
        filtering_stats=filtering_stats or {},
        llm_budget=llm_budget or {},
        transition_log=transition_log or [],
        memory_hits=memory_hits or [],
    )

    sarif_path: Path | None = None
    if mode == "ci":
        from .report_sarif import write_sarif_report

        sarif_path = write_sarif_report(audit_result, output_dir / "report.sarif")

    pdf_path: Path | None = None
    try:
        from .report_pdf import write_pdf_report

        pdf_path = write_pdf_report(audit_result, output_dir / "audit-report.pdf")
    except ImportError:
        pass

    report_paths = ReportPaths(
        json_path=json_path,
        markdown_path=markdown_path,
        html_path=html_path,
        pdf_path=pdf_path,
        sarif_path=sarif_path,
    )

    try:
        from .storage import AuditStorage

        storage = AuditStorage(output_dir / "audit.db")
        storage.save_audit(audit_result, report_paths)
    except Exception:
        pass

    return report_paths


def _build_summary(findings: list[Finding], evidence_graphs: list[EvidenceGraph]) -> dict[str, int]:
    summary = {"total": len(findings), "critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
    for finding in findings:
        key = finding.severity.lower()
        summary[key] = summary.get(key, 0) + 1
    summary["candidate"] = sum(1 for graph in evidence_graphs if graph.decision == "Candidate")
    summary["likely"] = sum(1 for graph in evidence_graphs if graph.decision == "Likely")
    summary["reviewed"] = sum(1 for graph in evidence_graphs if graph.decision == "Reviewed")
    summary["verified"] = sum(1 for graph in evidence_graphs if graph.decision == "Verified")
    summary["confirmed"] = sum(1 for graph in evidence_graphs if graph.decision == "Confirmed")
    summary["needs_verification"] = sum(1 for graph in evidence_graphs if graph.decision == "Needs Verification")
    summary["needs_review"] = sum(1 for graph in evidence_graphs if graph.decision == "Needs Review")
    summary["rejected"] = sum(1 for graph in evidence_graphs if graph.decision == "Rejected")
    summary["priority"] = sum(1 for finding in findings if finding.metadata.get("triage_tier") == "priority")
    summary["review_queue"] = sum(1 for finding in findings if finding.metadata.get("triage_tier") == "review")
    summary["context"] = sum(1 for finding in findings if finding.metadata.get("triage_tier") == "context")
    return summary


def _render_markdown(
    profile: RepositoryProfile,
    findings: list[Finding],
    scanner_results: list[ScannerResult],
    reviews: list[FindingReview],
    validations: list[ValidationResult],
    evidence_graphs: list[EvidenceGraph],
    evidence_ledger: list[EvidenceLedgerEntry],
    agent_steps: list[AgentStep],
    mode: str,
    filtering_stats: dict[str, int] | None = None,
    llm_budget: dict[str, Any] | None = None,
    iterations: list[IterationRecord] | None = None,
    search_results: list[BeamSearchResult] | None = None,
) -> str:
    review_by_id = {review.finding_id: review for review in reviews}
    validation_by_id = {validation.finding_id: validation for validation in validations}
    graph_by_id = {graph.finding_id: graph for graph in evidence_graphs}
    iterations_by_id: dict[str, list[IterationRecord]] = {}
    for item in iterations or []:
        iterations_by_id.setdefault(item.finding_id, []).append(item)
    search_by_id = {item.finding_id: item for item in search_results or []}
    filtering_stats = filtering_stats or {}
    llm_budget = llm_budget or {}
    summary = _build_summary(findings, evidence_graphs)

    lines = [
        "# AgentAudit-LookSec Audit Report",
        "",
        "## Project Overview",
        "",
        f"- Audit mode: `{mode}`",
        f"- Project path: `{profile.root}`",
        f"- Source files: {len(profile.source_files)}",
        f"- Languages: {_format_languages(profile.languages)}",
        f"- Frameworks: {', '.join(profile.frameworks) if profile.frameworks else 'None detected'}",
        f"- Dependency files: {', '.join(profile.dependency_files) if profile.dependency_files else 'None found'}",
        f"- Entry points: {len(profile.entry_points)}",
        f"- Symbols indexed: {len(profile.symbols)}",
        f"- Data-flow facts: {len(profile.data_flows)}",
        "",
        "## Executive Summary",
        "",
        "> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.",
        "",
        f"- Candidate findings: {len(findings)}",
        f"- Critical / High: {summary.get('critical', 0) + summary.get('high', 0)}",
        f"- Priority triage: {summary.get('priority', 0)}",
        f"- Verified / Confirmed: {summary.get('verified', 0) + summary.get('confirmed', 0)}",
        f"- Rejected: {summary.get('rejected', 0)}",
        f"- Filtering statistics: `{json.dumps(filtering_stats, ensure_ascii=False)}`",
        f"- LLM budget record: `{json.dumps(llm_budget, ensure_ascii=False)}`",
        f"- Cost-aware evidence iterations: {len(iterations or [])}",
        f"- Beam / MCTS candidate searches: {len(search_results or [])}",
        "",
        "## Agent Execution",
        "",
    ]

    if agent_steps:
        lines.extend(["| Agent | Action | Status | Detail |", "| --- | --- | --- | --- |"])
        for step in agent_steps:
            lines.append(
                f"| {_cell(step.agent)} | {_cell(step.action)} | {_cell(step.status)} | {_cell(step.detail)} |"
            )
        lines.append("")
    else:
        lines.extend(["No agent execution steps were recorded.", ""])

    lines.extend(
        [
            "## Risk Summary",
            "",
            f"- Candidate findings: {len(findings)}",
            f"- Reviewed findings: {len(reviews)}",
            f"- Validation artifacts: {len(validations)}",
            f"- Evidence graphs: {len(evidence_graphs)}",
            f"- Evidence ledger entries: {len(evidence_ledger)}",
            "",
        ]
    )

    if scanner_results:
        lines.extend(
            [
                "## Tool Execution",
                "",
                "| Scanner | Status | Findings | Duration | Message | Artifacts |",
                "| --- | --- | ---: | ---: | --- | --- |",
            ]
        )
        for result in scanner_results:
            lines.append(
                f"| {_cell(result.name)} | {_cell(result.status)} | {len(result.findings)} | "
                f"{result.duration_seconds:.2f}s | {_cell(result.message)} | "
                f"{_cell(', '.join(result.artifacts) if result.artifacts else '-')} |"
            )
        lines.append("")

    if not findings:
        lines.extend(["No candidate security findings were reported by the enabled scanners.", ""])
        return "\n".join(lines)

    lines.extend(
        [
            "## Findings",
            "",
            "| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |",
            "| --- | --- | --- | --- | ---: | --- | --- | ---: |",
        ]
    )
    for finding in findings:
        graph = graph_by_id.get(finding.finding_id)
        lines.append(
            f"| {_cell(finding.severity)} | {_cell(str(finding.metadata.get('triage_tier', 'context')))} | "
            f"{_cell(finding.category)} | `{finding.file_path}` | "
            f"{finding.line} | {_cell(finding.title)} | {_cell(graph.decision if graph else 'N/A')} | "
            f"{graph.coverage if graph else 0:.2f} |"
        )

    lines.extend(["", "## Finding Details", ""])
    for index, finding in enumerate(findings, start=1):
        graph = graph_by_id.get(finding.finding_id)
        review = review_by_id.get(finding.finding_id)
        validation = validation_by_id.get(finding.finding_id)
        finding_iterations = iterations_by_id.get(finding.finding_id, [])
        search_result = search_by_id.get(finding.finding_id)
        lines.extend(
            [
                f"### {index}. {finding.title}",
                "",
                f"- Finding ID: `{finding.finding_id}`",
                f"- Category: {finding.category}",
                f"- Severity: {finding.severity}",
                f"- Confidence: {finding.confidence}",
                f"- Location: `{finding.file_path}:{finding.line}`",
                f"- Scanner: {finding.scanner}",
                "",
                "```text",
                finding.snippet.strip(),
                "```",
                "",
                f"Scanner evidence: {finding.evidence}",
                "",
                f"Recommendation: {finding.recommendation}",
                "",
            ]
        )
        if graph:
            lines.extend(
                [
                    "Evidence obligation graph:",
                    "",
                    f"- Decision: {graph.decision}",
                    f"- Coverage: {graph.coverage:.2f}",
                    f"- Missing evidence: {'; '.join(graph.missing_nodes) if graph.missing_nodes else 'None'}",
                    "",
                    "| Node | Status | Source | Detail |",
                    "| --- | --- | --- | --- |",
                ]
            )
            for node in graph.nodes:
                lines.append(
                    f"| {_cell(node.label)} | {_cell(node.status)} | "
                    f"{_cell(node.source or '-')} | {_cell(node.detail or '-')} |"
                )
            lines.append("")
        lines.extend(["Tool / Agent evidence chain:", "", "| Producer | Node | Status | Cost | Evidence |", "| --- | --- | --- | --- | --- |"])
        for entry in evidence_ledger:
            if entry.finding_id == finding.finding_id:
                lines.append(
                    f"| {_cell(entry.producer)} | {_cell(entry.node_id)} | {_cell(entry.status)} | "
                    f"{_cell(entry.cost)} | {_cell(entry.evidence)} |"
                )
        lines.append("")
        lines.extend(["Cost-aware verification path:", ""])
        if finding_iterations:
            lines.extend(["| Iteration | Action | Target | Cost | Coverage | Reward | Detail |", "| ---: | --- | --- | --- | --- | ---: | --- |"])
            for item in finding_iterations:
                lines.append(
                    f"| {item.iteration} | {_cell(item.action_type)} | {_cell(item.target_node)} | {_cell(item.estimated_cost or '-')} | "
                    f"{item.coverage_before:.2f} → {item.coverage_after:.2f} | {item.reward:.4f} | {_cell(item.detail)} |"
                )
        else:
            lines.append("- No iteration was required or enabled for this candidate.")
        lines.extend(["", "Finite-depth search (Beam / MCTS):", ""])
        if search_result:
            lines.extend([
                f"- Converged: {search_result.converged}",
                f"- Best decision: {search_result.best_decision}",
                f"- Best reward: {search_result.best_reward:.4f}",
                f"- Best coverage: {search_result.best_coverage:.2f}",
                "- Best path: " + " → ".join(
                    f"{action.action_type}({action.target_node}, {action.estimated_cost})"
                    for action in search_result.best_path
                ),
            ])
        else:
            lines.append("- Not triggered; finite-depth search is reserved for complex high-risk candidates.")
        lines.append("")
        if review:
            lines.extend(
                [
                    "Review conclusion:",
                    "",
                    f"- Reviewer: {review.reviewer}",
                    f"- Verdict: {review.verdict}",
                    f"- Confidence: {review.confidence}",
                    f"- Rationale: {review.rationale}",
                    f"- Risk adjustment: {review.risk_adjustment}",
                    "",
                    "Review evidence chain:",
                    "",
                ]
            )
            lines.extend(f"- {item}" for item in review.evidence_chain)
            lines.extend(["", "Validation plan:", ""])
            lines.extend(f"- {item}" for item in review.validation_plan)
            lines.extend(["", "Possible false-positive conditions:", ""])
            lines.extend(f"- {item}" for item in review.false_positive_notes)
            lines.append("")
        if validation:
            lines.extend(
                [
                    "Automatic validation artifact:",
                    "",
                    f"- Status: {validation.status}",
                    f"- Type: {validation.validation_type}",
                    f"- Safety level: {validation.safety_level}",
                    f"- Summary: {validation.summary}",
                    "",
                    "Validation steps:",
                    "",
                ]
            )
            lines.extend(f"- {item}" for item in validation.steps)
            if validation.evidence:
                lines.extend(["", "Validation evidence:", ""])
                lines.extend(f"- {item}" for item in validation.evidence)
            if validation.payloads:
                lines.extend(["", "Safe payloads:", ""])
                lines.extend(f"- `{payload}`" for payload in validation.payloads)
            if validation.artifacts:
                lines.extend(["", "Generated artifacts:", ""])
                lines.extend(f"- `{artifact}`" for artifact in validation.artifacts)
            if validation.limitations:
                lines.extend(["", "Limitations:", ""])
                lines.extend(f"- {item}" for item in validation.limitations)
            lines.append("")

    return "\n".join(lines)


def _format_languages(languages: dict[str, int]) -> str:
    if not languages:
        return "Unknown"
    return ", ".join(f"{language}({count})" for language, count in languages.items())


def _cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").strip()
