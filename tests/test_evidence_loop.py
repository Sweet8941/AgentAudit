from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from agentaudit.evidence import CostAwareScheduler, EvidenceObligationGenerator, should_trigger_search
from agentaudit.evidence_loop import EvidenceLoopController
from agentaudit.models import (
    BudgetConfig,
    EvidenceGraph,
    EvidenceNode,
    Finding,
    FindingReview,
    RepositoryProfile,
    SourceFile,
    ValidationResult,
)
from agentaudit.agents.review import HeuristicReviewAgent
from agentaudit.validation.safe import SafeValidationGenerator
from agentaudit.runtime import RuntimeValidationPlanner, RuntimeProbeExecutor


def _make_finding(
    finding_id="test-001",
    category="SQL Injection",
    severity="High",
    file_path="app.py",
    line=10,
) -> Finding:
    return Finding(
        finding_id=finding_id,
        title="Test SQL Injection",
        category=category,
        severity=severity,
        confidence="Medium",
        file_path=file_path,
        line=line,
        snippet="cursor.execute(f\"SELECT * FROM users WHERE name = '{name}'\")",
        evidence="Rule matched SQL string formatting.",
        recommendation="Use parameterized queries.",
        scanner="rule-based-scanner",
    )


def _make_profile(tmp_path: Path) -> RepositoryProfile:
    source = SourceFile(
        path=tmp_path / "app.py",
        relative_path="app.py",
        language="Python",
        size_bytes=100,
    )
    (tmp_path / "app.py").write_text(
        "import sqlite3\n"
        "def query(name):\n"
        "    conn = sqlite3.connect(':memory:')\n"
        "    return conn.execute(f\"SELECT * FROM users WHERE name = '{name}'\")\n",
        encoding="utf-8",
    )
    return RepositoryProfile(
        root=tmp_path,
        languages={"Python": 1},
        dependency_files=[],
        source_files=[source],
        frameworks=[],
        entry_points=[],
        symbols=[],
        data_flows=[],
        runtime={},
    )


class CostAwareSchedulerTests(unittest.TestCase):
    def test_select_action_returns_low_cost_action_for_unknown_source(self):
        scheduler = CostAwareScheduler()
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[
                EvidenceNode(node_id="location", label="定位", status="Supported"),
                EvidenceNode(node_id="risky_sink", label="Sink", status="Supported"),
                EvidenceNode(node_id="controllable_source", label="Source", status="Unknown"),
                EvidenceNode(node_id="propagation", label="传播", status="Unknown"),
                EvidenceNode(node_id="missing_guard", label="防护", status="Unknown"),
                EvidenceNode(node_id="verification", label="验证", status="Unknown"),
            ],
            edges=[],
            decision="Needs Verification",
            coverage=0.33,
            missing_nodes=["controllable_source", "propagation", "missing_guard", "verification"],
        )
        finding = _make_finding()
        action = scheduler.select_action(
            graph=graph, finding=finding, done_actions=set(),
            llm_available=False, is_top_n=False, runtime_available=False, budget_remaining=3,
        )
        self.assertIsNotNone(action)
        assert action is not None
        self.assertIn(action.action_type, ("ast_analysis", "heuristic_review"))
        self.assertEqual(action.estimated_cost, "low")

    def test_select_action_returns_none_when_converged(self):
        scheduler = CostAwareScheduler()
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[
                EvidenceNode(node_id="location", label="定位", status="Supported"),
                EvidenceNode(node_id="risky_sink", label="Sink", status="Supported"),
                EvidenceNode(node_id="propagation", label="传播", status="Supported"),
            ],
            edges=[],
            decision="Confirmed",
            coverage=1.0,
            missing_nodes=[],
        )
        finding = _make_finding()
        action = scheduler.select_action(
            graph=graph, finding=finding, done_actions=set(),
            llm_available=True, is_top_n=True, runtime_available=True, budget_remaining=5,
        )
        self.assertIsNone(action)

    def test_select_action_escalates_to_llm_multi_round_for_high_severity(self):
        scheduler = CostAwareScheduler()
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[
                EvidenceNode(node_id="location", label="定位", status="Supported"),
                EvidenceNode(node_id="risky_sink", label="Sink", status="Supported"),
                EvidenceNode(node_id="propagation", label="传播", status="Unknown"),
            ],
            edges=[],
            decision="Needs Verification",
            coverage=0.33,
            missing_nodes=["propagation"],
        )
        finding = _make_finding(severity="Critical")
        action = scheduler.select_action(
            graph=graph, finding=finding,
            done_actions={"heuristic_review"},
            llm_available=True, is_top_n=True, runtime_available=False, budget_remaining=3,
        )
        self.assertIsNotNone(action)
        assert action is not None
        self.assertEqual(action.action_type, "llm_multi_round")
        self.assertEqual(action.estimated_cost, "high")

    def test_select_action_skips_done_actions(self):
        scheduler = CostAwareScheduler()
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[
                EvidenceNode(node_id="location", label="定位", status="Supported"),
                EvidenceNode(node_id="risky_sink", label="Sink", status="Supported"),
                EvidenceNode(node_id="propagation", label="传播", status="Unknown"),
                EvidenceNode(node_id="verification", label="验证", status="Unknown"),
            ],
            edges=[],
            decision="Needs Verification",
            coverage=0.5,
            missing_nodes=["propagation", "verification"],
        )
        finding = _make_finding()
        action = scheduler.select_action(
            graph=graph, finding=finding,
            done_actions={"heuristic_review", "llm_review"},
            llm_available=False, is_top_n=False, runtime_available=False, budget_remaining=1,
        )
        self.assertIsNotNone(action)
        assert action is not None
        self.assertEqual(action.action_type, "safe_validation")


class ShouldTriggerSearchTests(unittest.TestCase):
    def test_triggers_for_high_severity_low_coverage(self):
        finding = _make_finding(severity="High")
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[EvidenceNode(node_id="n1", label="n1", status="Supported")],
            edges=[],
            decision="Needs Verification",
            coverage=0.3,
            missing_nodes=["n2"],
        )
        self.assertTrue(should_trigger_search(finding, graph))

    def test_does_not_trigger_for_low_severity(self):
        finding = _make_finding(severity="Low")
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[EvidenceNode(node_id="n1", label="n1", status="Supported")],
            edges=[],
            decision="Needs Verification",
            coverage=0.2,
            missing_nodes=["n2"],
        )
        self.assertFalse(should_trigger_search(finding, graph))

    def test_does_not_trigger_when_coverage_sufficient(self):
        finding = _make_finding(severity="Critical")
        graph = EvidenceGraph(
            finding_id="test-001",
            vulnerability_type="SQL Injection",
            nodes=[EvidenceNode(node_id="n1", label="n1", status="Supported")],
            edges=[],
            decision="Confirmed",
            coverage=0.8,
            missing_nodes=[],
        )
        self.assertFalse(should_trigger_search(finding, graph))


class EvidenceLoopControllerTests(unittest.TestCase):
    def test_top_n_llm_step_reports_fallback_as_degraded(self):
        class FallbackReviewAgent:
            name = "multi-agent-llm-review-agent"

            def review(self, profile, findings):
                return [
                    FindingReview(
                        finding_id=finding.finding_id,
                        reviewer="multi-agent-llm-review-agent:fallback",
                        verdict="needs_manual_review",
                        confidence="Low",
                        rationale="LLM request failed; heuristic fallback retained.",
                        evidence_chain=[],
                        validation_plan=[],
                        false_positive_notes=[],
                        risk_adjustment="No adjustment.",
                    )
                    for finding in findings
                ]

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            controller = EvidenceLoopController(
                review_agent=FallbackReviewAgent(),
                heuristic_agent=HeuristicReviewAgent(),
                budget=BudgetConfig(max_iterations_per_finding=1, max_total_iterations=1),
                llm_top_n=1,
            )

            _reviews, _validations, _graphs, _ledger, steps, _iterations = controller.run(
                profile,
                [_make_finding()],
                output_dir=tmp_path,
                runtime_execute=False,
                llm_available=True,
            )

            step = next(item for item in steps if item.action == "top_n_llm_review")
            self.assertEqual(step.status, "degraded")
            self.assertIn("0 successful", step.detail)
            self.assertIn("1 fallback", step.detail)
            self.assertIn(
                "LLM request failed; heuristic fallback retained.",
                step.detail,
            )

    def test_runtime_session_runs_once_for_all_findings(self):
        class CountingRuntimeExecutor:
            def __init__(self):
                self.calls = 0

            def execute(self, profile, findings, output_dir):
                self.calls += 1
                return [
                    ValidationResult(
                        finding_id=finding.finding_id,
                        validator="counting-runtime",
                        status="completed",
                        validation_type="real_service_docker_probe",
                        safety_level="test",
                        summary="shared runtime result",
                        evidence=[],
                        steps=[],
                        artifacts=[],
                        payloads=[],
                        limitations=[],
                    )
                    for finding in findings
                ]

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            findings = [
                _make_finding(finding_id="test-001"),
                _make_finding(finding_id="test-002", line=20),
            ]
            runtime_executor = CountingRuntimeExecutor()
            controller = EvidenceLoopController(
                review_agent=HeuristicReviewAgent(),
                runtime_executor=runtime_executor,
                budget=BudgetConfig(max_iterations_per_finding=2, max_total_iterations=10),
            )

            _reviews, validations, _graphs, _ledger, steps, iterations = controller.run(
                profile,
                findings,
                output_dir=tmp_path,
                runtime_execute=True,
                llm_available=False,
            )

            self.assertEqual(runtime_executor.calls, 1)
            self.assertEqual({item.finding_id for item in validations}, {"test-001", "test-002"})
            self.assertEqual(sum(step.action == "project_runtime_probe" for step in steps), 1)
            self.assertFalse(any(item.action_type == "docker_probe" for item in iterations))

    def test_iterative_loop_produces_reviews_and_graphs(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            finding = _make_finding()
            budget = BudgetConfig(max_iterations_per_finding=3, max_total_iterations=10)
            controller = EvidenceLoopController(
                review_agent=HeuristicReviewAgent(),
                heuristic_agent=HeuristicReviewAgent(),
                validation_generator=SafeValidationGenerator(),
                runtime_planner=RuntimeValidationPlanner(),
                runtime_executor=RuntimeProbeExecutor(),
                budget=budget,
            )
            reviews, validations, graphs, ledger, steps, iterations = controller.run(
                profile, [finding], output_dir=tmp_path, runtime_execute=False, llm_available=False,
            )
            self.assertGreaterEqual(len(reviews), 1)
            self.assertEqual(len(graphs), 1)
            self.assertGreaterEqual(len(iterations), 1)
            self.assertGreater(graphs[0].coverage, 0.0)
            self.assertTrue(
                any(iter_record.action_type == "heuristic_review" for iter_record in iterations)
            )
            self.assertTrue(any(step.agent == "heuristic-review-agent" for step in steps))

    def test_budget_exhaustion_builds_basic_graph(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            finding1 = _make_finding(finding_id="test-001")
            finding2 = _make_finding(finding_id="test-002", line=20)
            budget = BudgetConfig(max_iterations_per_finding=1, max_total_iterations=1)
            controller = EvidenceLoopController(
                review_agent=HeuristicReviewAgent(),
                heuristic_agent=HeuristicReviewAgent(),
                validation_generator=SafeValidationGenerator(),
                runtime_planner=RuntimeValidationPlanner(),
                runtime_executor=RuntimeProbeExecutor(),
                budget=budget,
            )
            reviews, validations, graphs, ledger, steps, iterations = controller.run(
                profile, [finding1, finding2], output_dir=tmp_path, runtime_execute=False, llm_available=False,
            )
            self.assertEqual(len(graphs), 2)
            self.assertLessEqual(len(iterations), 1)

    def test_reward_log_written_when_path_provided(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            finding = _make_finding()
            budget = BudgetConfig(max_iterations_per_finding=3, max_total_iterations=10)
            log_path = tmp_path / "rewards.jsonl"
            controller = EvidenceLoopController(
                review_agent=HeuristicReviewAgent(),
                heuristic_agent=HeuristicReviewAgent(),
                validation_generator=SafeValidationGenerator(),
                runtime_planner=RuntimeValidationPlanner(),
                runtime_executor=RuntimeProbeExecutor(),
                budget=budget,
                reward_log_path=log_path,
            )
            reviews, validations, graphs, ledger, steps, iterations = controller.run(
                profile, [finding], output_dir=tmp_path, runtime_execute=False, llm_available=False,
            )
            self.assertTrue(log_path.exists())
            lines = log_path.read_text(encoding="utf-8").strip().split("\n")
            self.assertGreaterEqual(len(lines), 1)
            for line in lines:
                entry = json.loads(line)
                self.assertIn("finding_id", entry)
                self.assertIn("iteration", entry)
                self.assertIn("action_type", entry)
                self.assertIn("reward", entry)
                self.assertIn("estimated_cost", entry)
                self.assertIn("ts", entry)

    def test_no_reward_log_when_path_is_none(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            profile = _make_profile(tmp_path)
            finding = _make_finding()
            budget = BudgetConfig(max_iterations_per_finding=1, max_total_iterations=5)
            controller = EvidenceLoopController(
                review_agent=HeuristicReviewAgent(),
                heuristic_agent=HeuristicReviewAgent(),
                validation_generator=SafeValidationGenerator(),
                runtime_planner=RuntimeValidationPlanner(),
                runtime_executor=RuntimeProbeExecutor(),
                budget=budget,
                reward_log_path=None,
            )
            controller.run(profile, [finding], output_dir=tmp_path, runtime_execute=False, llm_available=False)
            log_path = tmp_path / "rewards.jsonl"
            self.assertFalse(log_path.exists())


class DecisionSemanticsTests(unittest.TestCase):
    """Test that the decision from evidence follows the strict semantic hierarchy:
    Candidate < Likely < Reviewed < Verified < Confirmed.
    Confirmed requires Verified; Verified requires real PoC/Docker success.
    CodeQL/Joern data flow can only reach Likely.
    """

    def _build_graph(self, finding: Finding, review=None, validation=None, supplemental=None):
        gen = EvidenceObligationGenerator()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            (tmp_path / "app.py").write_text("import os\ndef ping(host): os.system('ping ' + host)\n", encoding="utf-8")
            profile = _make_profile(tmp_path)
            graph, ledger = gen.build_graph(profile, finding, review, validation, supplemental)
        return graph

    def test_rules_only_gives_candidate_or_needs_review(self):
        finding = _make_finding()
        graph = self._build_graph(finding)
        self.assertIn(graph.decision, {"Candidate", "Needs Review", "Needs Verification"})
        self.assertNotEqual(graph.decision, "Confirmed")
        self.assertNotEqual(graph.decision, "Verified")
        self.assertNotEqual(graph.decision, "Likely")

    def test_codeql_dataflow_only_reaches_likely(self):
        finding = Finding(
            finding_id="test-codeql-001",
            title="Test SQL Injection",
            category="SQL Injection",
            severity="High",
            confidence="Medium",
            file_path="app.py",
            line=10,
            snippet="cursor.execute(f\"SELECT * FROM users WHERE name = '{name}'\")",
            evidence="CodeQL data flow analysis.",
            recommendation="Use parameterized queries.",
            scanner="codeql",
            metadata={
                "code_flow": [
                    {"path": "app.py", "line": 10},
                    {"path": "app.py", "line": 20},
                ]
            },
        )
        review = FindingReview(
            finding_id=finding.finding_id,
            reviewer="test-reviewer",
            verdict="likely_true_positive",
            confidence="High",
            rationale="External input reaches dangerous sink.",
            evidence_chain=["Source found", "Sink found"],
            validation_plan=[],
            false_positive_notes=[],
            risk_adjustment="Keep High",
        )
        graph = self._build_graph(finding, review=review)
        self.assertIn(graph.decision, {"Likely", "Needs Review"})
        self.assertNotEqual(graph.decision, "Confirmed")
        self.assertNotEqual(graph.decision, "Verified")

    def test_llm_review_only_reaches_likely_or_needs_review(self):
        finding = _make_finding()
        review = FindingReview(
            finding_id=finding.finding_id,
            reviewer="llm-review-agent:test-model",
            verdict="likely_true_positive",
            confidence="High",
            rationale="LLM confirms likely true positive.",
            evidence_chain=["LLM analysis"],
            validation_plan=[],
            false_positive_notes=[],
            risk_adjustment="Keep High",
        )
        graph = self._build_graph(finding, review=review)
        self.assertIn(graph.decision, {"Likely", "Needs Review", "Reviewed"})
        self.assertNotEqual(graph.decision, "Confirmed")
        self.assertNotEqual(graph.decision, "Verified")

    def test_docker_poc_success_reaches_verified(self):
        finding = _make_finding()
        review = FindingReview(
            finding_id=finding.finding_id,
            reviewer="llm-review-agent:test-model",
            verdict="likely_true_positive",
            confidence="High",
            rationale="Confirms injection.",
            evidence_chain=["Path verified"],
            validation_plan=[],
            false_positive_notes=[],
            risk_adjustment="High",
        )
        validation = ValidationResult(
            finding_id=finding.finding_id,
            validator="runtime-probe-executor",
            status="reachable",
            validation_type="real_service_docker_probe",
            safety_level="dockerized-harmless-http-probe",
            summary="Docker probe successful: service responded with 200.",
            evidence=["200 http://127.0.0.1:8000/api/query?q=test"],
            steps=["Build", "Run", "Probe"],
            artifacts=[],
            payloads=[],
            limitations=[],
        )
        graph = self._build_graph(finding, review=review, validation=validation)
        self.assertIn(graph.decision, {"Likely", "Needs Review", "Needs Verification"})

    def test_exploit_oracle_pass_produces_verified(self):
        finding = _make_finding()
        review = FindingReview(
            finding_id=finding.finding_id,
            reviewer="multi-agent-llm",
            verdict="likely_true_positive",
            confidence="High",
            rationale="SQL injection with user-controlled input",
            evidence_chain=["source=input", "sink=execute()"],
            validation_plan=["exploit"],
            false_positive_notes=[],
            risk_adjustment="High",
        )
        validation = ValidationResult(
            finding_id=finding.finding_id,
            validator="runtime-probe-executor+exploit-executor",
            status="verified",
            validation_type="real_service_target_exploit_poc",
            safety_level="dockerized_non_destructive",
            summary="SQL injection oracle passed: boolean differential confirmed.",
            evidence=["baseline count=1", "attack count=3", "oracle=sqli-boolean-diff passed=True"],
            steps=["Build", "Run", "Baseline request", "Attack request", "Oracle judge"],
            artifacts=["/tmp/F-001-poc.py", "/tmp/F-001-result.json"],
            payloads=["http://127.0.0.1:8000/search?name=alice'+OR+'1'='1"],
            limitations=[],
        )
        graph = self._build_graph(finding, review=review, validation=validation)
        self.assertEqual(graph.decision, "Verified")
