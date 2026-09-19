"""Agent I/O contracts and transition logging for auditable multi-agent collaboration.

Each Agent has a defined input/output contract. Every state transition is logged
with agent name, finding ID, tool calls, output, duration, and failure reason.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class AgentContract:
    """Defines the input/output schema for an Agent."""
    agent_name: str
    input_schema: dict[str, str]   # field_name -> type description
    output_schema: dict[str, str]  # field_name -> type description
    description: str


# Pre-defined contracts for each agent in the system
AGENT_CONTRACTS: dict[str, AgentContract] = {
    "recon-agent": AgentContract(
        agent_name="recon-agent",
        input_schema={"target_path": "Path", "mode": "str"},
        output_schema={"languages": "dict[str,int]", "frameworks": "list[str]", "entry_points": "list[dict]", "dependency_files": "list[str]", "source_file_count": "int"},
        description="Repository understanding: identify languages, frameworks, entry points, and dependencies.",
    ),
    "scanner-agent": AgentContract(
        agent_name="scanner-agent",
        input_schema={"profile": "RepositoryProfile", "scanner_names": "list[str]", "mode": "str"},
        output_schema={"findings": "list[Finding]", "scanner_results": "list[ScannerResult]", "filtering_stats": "dict"},
        description="Static analysis scanning: run SAST/secret/deps scanners to produce candidate findings.",
    ),
    "evidence-planner": AgentContract(
        agent_name="evidence-planner",
        input_schema={"findings": "list[Finding]", "evidence_ledger": "list[EvidenceLedgerEntry]", "budget_remaining": "int"},
        output_schema={"next_actions": "list[VerificationAction]", "cost_estimates": "dict[str,str]"},
        description="Analyze evidence gaps and decide which tool to call next, with cost awareness.",
    ),
    "verifier-agent": AgentContract(
        agent_name="verifier-agent",
        input_schema={"finding": "Finding", "code_context": "str", "tool_results": "list[EvidenceLedgerEntry]"},
        output_schema={"verdict": "str", "confidence": "str", "rationale": "str", "evidence_chain": "list[str]"},
        description="Independent review: verify or refute a candidate finding using LLM or heuristic analysis.",
    ),
    "poc-agent": AgentContract(
        agent_name="poc-agent",
        input_schema={"finding": "Finding", "runtime_profile": "dict", "output_dir": "Path"},
        output_schema={"validation_result": "ValidationResult", "poc_artifacts": "list[str]"},
        description="Generate safe PoC and/or Docker runtime validation for a finding.",
    ),
    "report-agent": AgentContract(
        agent_name="report-agent",
        input_schema={"findings": "list[Finding]", "reviews": "list[FindingReview]", "validations": "list[ValidationResult]", "evidence_graphs": "list[EvidenceGraph]", "ledger": "list[EvidenceLedgerEntry]"},
        output_schema={"report_paths": "dict[str,Path]"},
        description="Generate structured audit report in JSON/Markdown/HTML/PDF/SARIF formats.",
    ),
    "llm-scanner": AgentContract(
        agent_name="llm-scanner",
        input_schema={"finding": "Finding", "context": "FindingContext", "role": "str"},
        output_schema={"verdict": "str", "rationale": "str", "evidence_chain": "list[str]"},
        description="LLM-based business logic discovery for Top-N high-risk cross-tool-consistent candidates only.",
    ),
}


@dataclass(frozen=True)
class TransitionLog:
    """Record of a single state transition in the audit pipeline."""
    from_stage: str
    to_stage: str
    agent: str
    finding_id: str
    tool_calls: list[str]
    output_summary: str
    duration_seconds: float
    failure_reason: str
    timestamp: str
