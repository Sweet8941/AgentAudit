from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from agentaudit.agents.review import HeuristicReviewAgent
from agentaudit.evidence_loop import EvidenceLoopController
from agentaudit.models import (
    BudgetConfig,
    Finding,
    FindingReview,
    RepositoryProfile,
    SourceFile,
)


def _finding(finding_id: str, severity: str) -> Finding:
    return Finding(
        finding_id=finding_id,
        title="SQL string interpolation",
        category="SQL Injection",
        severity=severity,
        confidence="Medium",
        file_path="app.py",
        line=2,
        snippet='cursor.execute(f"SELECT {name}")',
        evidence="Untrusted input reaches a SQL query.",
        recommendation="Use parameters.",
        scanner="rule-based-scanner",
    )


def _profile(root: Path) -> RepositoryProfile:
    source = root / "app.py"
    source.write_text('cursor.execute(f"SELECT {name}")\n', encoding="utf-8")
    return RepositoryProfile(
        root=root,
        languages={"Python": 1},
        dependency_files=[],
        source_files=[SourceFile(source, "app.py", "Python", source.stat().st_size)],
    )


class RecordingReviewAgent:
    name = "recording-llm-agent"

    def __init__(self) -> None:
        self.reviewed: list[str] = []

    def review_one(self, profile: RepositoryProfile, finding: Finding) -> FindingReview:
        self.reviewed.append(finding.finding_id)
        return FindingReview(
            finding_id=finding.finding_id,
            reviewer=self.name,
            verdict="needs_manual_review",
            confidence="Medium",
            rationale="Recorded LLM review.",
            evidence_chain=[],
            validation_plan=[],
            false_positive_notes=[],
            risk_adjustment="unchanged",
        )

    def review(self, profile: RepositoryProfile, findings: list[Finding]) -> list[FindingReview]:
        return [self.review_one(profile, finding) for finding in findings]


class LLMSchedulingTests(unittest.TestCase):
    def test_top_n_reviews_do_not_depend_on_evidence_iteration_budget(self) -> None:
        review_agent = RecordingReviewAgent()
        controller = EvidenceLoopController(
            review_agent=review_agent,
            heuristic_agent=HeuristicReviewAgent(),
            budget=BudgetConfig(
                max_iterations_per_finding=0,
                max_total_iterations=0,
                enable_search=False,
                search_mode="none",
            ),
            llm_top_n=1,
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            controller.run(
                _profile(Path(temp_dir)),
                [_finding("critical", "High")],
                output_dir=None,
                runtime_execute=False,
                llm_available=True,
            )

        self.assertEqual(review_agent.reviewed, ["critical"])

    def test_top_n_findings_are_processed_before_other_findings(self) -> None:
        review_agent = RecordingReviewAgent()
        controller = EvidenceLoopController(
            review_agent=review_agent,
            heuristic_agent=HeuristicReviewAgent(),
            budget=BudgetConfig(
                max_iterations_per_finding=0,
                max_total_iterations=0,
                enable_search=False,
                search_mode="none",
            ),
            llm_top_n=1,
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            controller.run(
                _profile(Path(temp_dir)),
                [_finding("low-first", "Low"), _finding("critical-second", "Critical")],
                output_dir=None,
                runtime_execute=False,
                llm_available=True,
            )

        self.assertEqual(review_agent.reviewed, ["critical-second"])


if __name__ == "__main__":
    unittest.main()
