from __future__ import annotations

from dataclasses import dataclass

from agentaudit.models import BudgetConfig


@dataclass(frozen=True)
class ModeProfile:
    name: str
    scanners: tuple[str, ...]
    enable_evidence_loop: bool
    enable_search: bool
    default_search: str
    enable_rag: bool
    enable_llm_default: bool
    enable_docker: bool
    max_iterations_per_finding: int
    max_total_iterations: int
    output_formats: tuple[str, ...]
    interactive: bool
    log_rewards_jsonl: bool

    def to_budget_config(
        self,
        iterations_override: int | None = None,
        total_override: int | None = None,
        search_override: str | None = None,
    ) -> BudgetConfig:
        return BudgetConfig(
            max_iterations_per_finding=iterations_override if iterations_override is not None else self.max_iterations_per_finding,
            max_total_iterations=total_override if total_override is not None else self.max_total_iterations,
            enable_search=self.enable_search,
            search_mode=search_override if search_override is not None else self.default_search,
        )


MODE_PROFILES: dict[str, ModeProfile] = {
    "fast": ModeProfile(
        name="fast",
        scanners=("rules",),
        enable_evidence_loop=False,
        enable_search=False,
        default_search="none",
        enable_rag=False,
        enable_llm_default=False,
        enable_docker=False,
        max_iterations_per_finding=0,
        max_total_iterations=0,
        output_formats=("json", "md", "html"),
        interactive=False,
        log_rewards_jsonl=False,
    ),
    "standard": ModeProfile(
        name="standard",
        scanners=("rules", "semgrep", "gitleaks"),
        enable_evidence_loop=True,
        enable_search=True,
        default_search="beam",
        enable_rag=True,
        enable_llm_default=False,
        enable_docker=False,
        max_iterations_per_finding=3,
        max_total_iterations=100,
        output_formats=("json", "md", "html"),
        interactive=False,
        log_rewards_jsonl=False,
    ),
    "deep": ModeProfile(
        name="deep",
        scanners=("rules", "semgrep", "gitleaks", "bandit", "osv", "pip-audit", "codeql", "joern"),
        enable_evidence_loop=True,
        enable_search=True,
        default_search="mcts",
        enable_rag=True,
        enable_llm_default=True,
        enable_docker=True,
        max_iterations_per_finding=5,
        max_total_iterations=200,
        output_formats=("json", "md", "html"),
        interactive=False,
        log_rewards_jsonl=False,
    ),
    "ci": ModeProfile(
        name="ci",
        scanners=("rules", "semgrep", "gitleaks"),
        enable_evidence_loop=False,
        enable_search=False,
        default_search="none",
        enable_rag=False,
        enable_llm_default=False,
        enable_docker=False,
        max_iterations_per_finding=0,
        max_total_iterations=0,
        output_formats=("sarif", "json"),
        interactive=False,
        log_rewards_jsonl=False,
    ),
    "research": ModeProfile(
        name="research",
        scanners=("rules", "semgrep", "gitleaks", "bandit", "osv", "pip-audit", "codeql", "joern"),
        enable_evidence_loop=True,
        enable_search=True,
        default_search="mcts",
        enable_rag=True,
        enable_llm_default=True,
        enable_docker=True,
        max_iterations_per_finding=8,
        max_total_iterations=500,
        output_formats=("json", "md", "html"),
        interactive=False,
        log_rewards_jsonl=True,
    ),
    "manual": ModeProfile(
        name="manual",
        scanners=("rules", "semgrep", "gitleaks"),
        enable_evidence_loop=True,
        enable_search=True,
        default_search="beam",
        enable_rag=False,
        enable_llm_default=False,
        enable_docker=False,
        max_iterations_per_finding=3,
        max_total_iterations=100,
        output_formats=("json", "md", "html"),
        interactive=True,
        log_rewards_jsonl=False,
    ),
}


def resolve_mode(name: str) -> ModeProfile:
    profile = MODE_PROFILES.get(name)
    if profile is None:
        raise ValueError(f"Unknown audit mode: {name!r}. Available: {', '.join(MODE_PROFILES)}")
    return profile
