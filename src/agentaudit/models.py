from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class SourceFile:
    path: Path
    relative_path: str
    language: str
    size_bytes: int


@dataclass(frozen=True)
class RepositoryProfile:
    root: Path
    languages: dict[str, int]
    dependency_files: list[str]
    source_files: list[SourceFile]
    frameworks: list[str] = field(default_factory=list)
    entry_points: list[dict[str, Any]] = field(default_factory=list)
    symbols: list[dict[str, Any]] = field(default_factory=list)
    data_flows: list[dict[str, Any]] = field(default_factory=list)
    runtime: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Finding:
    finding_id: str
    title: str
    category: str
    severity: str
    confidence: str
    file_path: str
    line: int
    snippet: str
    evidence: str
    recommendation: str
    scanner: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ScannerResult:
    name: str
    status: str
    message: str
    findings: list[Finding]
    duration_seconds: float = 0.0
    artifacts: list[str] = field(default_factory=list)

    def to_status_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "status": self.status,
            "message": self.message,
            "findings_count": len(self.findings),
            "duration_seconds": round(self.duration_seconds, 3),
            "artifacts": self.artifacts,
        }


@dataclass(frozen=True)
class FindingReview:
    finding_id: str
    reviewer: str
    verdict: str
    confidence: str
    rationale: str
    evidence_chain: list[str]
    validation_plan: list[str]
    false_positive_notes: list[str]
    risk_adjustment: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ValidationResult:
    finding_id: str
    validator: str
    status: str
    validation_type: str
    safety_level: str
    summary: str
    evidence: list[str]
    steps: list[str]
    artifacts: list[str]
    payloads: list[str]
    limitations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ExploitResult:
    """Result of an automated exploit attempt against a running service.

    Status semantics:
      - verified:   exploit oracle passed — vulnerability confirmed
      - attempted:  exploit ran but oracle did not pass
      - reachable:  service was reachable but exploit was not attempted
      - failed:     environment or execution error
    """
    finding_id: str
    exploit_type: str  # "sqli_boolean_diff" | "cmdi_canary" | "path_traversal_marker"
    status: str  # "verified" | "attempted" | "reachable" | "failed"
    baseline_request: dict[str, Any] = field(default_factory=dict)
    attack_request: dict[str, Any] = field(default_factory=dict)
    assertion_result: dict[str, Any] = field(default_factory=dict)
    artifacts: list[str] = field(default_factory=list)
    safety_level: str = "dockerized_non_destructive"
    summary: str = ""
    container_id: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class EvidenceNode:
    node_id: str
    label: str
    status: str = "Unknown"
    source: str = ""
    detail: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class EvidenceGraph:
    finding_id: str
    vulnerability_type: str
    nodes: list[EvidenceNode]
    edges: list[tuple[str, str]]
    decision: str
    coverage: float
    missing_nodes: list[str]

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["edges"] = [{"from": start, "to": end} for start, end in self.edges]
        return data


@dataclass(frozen=True)
class EvidenceLedgerEntry:
    finding_id: str
    node_id: str
    status: str
    producer: str
    evidence: str
    cost: str
    reproducible: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class AgentStep:
    agent: str
    action: str
    status: str
    detail: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ReportPaths:
    json_path: Path
    markdown_path: Path
    html_path: Path
    pdf_path: Path | None = None
    sarif_path: Path | None = None


# ---------------------------------------------------------------------------
# P0: Evidence-driven iterative loop and search data structures
# ---------------------------------------------------------------------------

ACTION_TYPES = (
    "ast_analysis",
    "heuristic_review",
    "llm_review",
    "llm_multi_round",
    "safe_validation",
    "docker_probe",
    "rag_lookup",
    "exploit_execute",
)

COST_RANK = {"low": 0, "medium": 1, "high": 2}


@dataclass(frozen=True)
class VerificationAction:
    """A single verification action that can be executed to fill an evidence gap."""

    action_type: str
    target_node: str
    estimated_cost: str  # "low" | "medium" | "high"
    description: str
    priority: float = 0.5

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class BudgetConfig:
    """Budget parameters for the evidence-driven iterative loop."""

    max_iterations_per_finding: int = 3
    max_total_iterations: int = 100
    enable_search: bool = True
    search_mode: str = "beam"  # "beam" | "mcts" | "none"
    beam_width: int = 3
    beam_max_depth: int = 4
    mcts_simulations: int = 20
    mcts_max_depth: int = 4
    max_search_findings: int = 3

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class IterationRecord:
    """Record of one iteration in the evidence-driven loop."""

    finding_id: str
    iteration: int
    action_type: str
    target_node: str
    coverage_before: float
    coverage_after: float
    reward: float
    detail: str
    estimated_cost: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class BeamSearchResult:
    """Result of a Beam Search over verification action sequences."""

    finding_id: str
    converged: bool
    best_path: list[VerificationAction]
    best_reward: float
    best_coverage: float
    best_decision: str
    iterations: int

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["best_path"] = [a.to_dict() for a in self.best_path]
        return data


@dataclass(frozen=True)
class AuditResult:
    profile: RepositoryProfile
    findings: list[Finding]
    scanner_results: list[ScannerResult]
    reviews: list[FindingReview]
    validations: list[ValidationResult]
    evidence_graphs: list[EvidenceGraph]
    evidence_ledger: list[EvidenceLedgerEntry]
    agent_steps: list[AgentStep]
    mode: str
    iterations: list[IterationRecord] = field(default_factory=list)
    search_results: list[BeamSearchResult] = field(default_factory=list)
    quality_findings: list[Finding] = field(default_factory=list)
    filtering_stats: dict[str, int] = field(default_factory=dict)
    llm_budget: dict[str, Any] = field(default_factory=dict)
    transition_log: list[dict[str, Any]] = field(default_factory=list)
    memory_hits: list[dict[str, Any]] = field(default_factory=list)
