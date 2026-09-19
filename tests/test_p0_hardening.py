from __future__ import annotations

import importlib.util
import json
import re
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from agentaudit.agents.orchestrator import OrchestratorAgent
from agentaudit.budget import LLMBudgetLedger
from agentaudit.models import BudgetConfig, RepositoryProfile
from agentaudit.runtime import (
    RuntimeProbeExecutor,
    _compose_safety_violations,
    _is_http_response,
    _render_dockerfile,
    _run_process,
    _runtime_writable_paths,
)


class BudgetCampaignTests(unittest.TestCase):
    def test_campaign_ledger_reloads_previous_spend(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "campaign.jsonl"
            first = LLMBudgetLedger(soft_limit_cny=5, hard_limit_cny=10, log_path=path)
            first.record_call("critic", "deepseek-ai/DeepSeek-V4-Pro", 500_000, 0, 0.1)

            second = LLMBudgetLedger(soft_limit_cny=5, hard_limit_cny=10, log_path=path)
            self.assertEqual(second.total_calls, 1)
            self.assertEqual(second.total_cost_cny, 6.0)
            self.assertFalse(second.can_afford("deepseek-ai/DeepSeek-V4-Pro", 300_000, 200_000))

    def test_research_mode_respects_explicit_iteration_budget(self) -> None:
        budget = BudgetConfig(
            max_iterations_per_finding=3,
            max_total_iterations=15,
            enable_search=True,
            search_mode="mcts",
        )
        orchestrator = OrchestratorAgent(budget=budget)

        with patch("agentaudit.agents.orchestrator.EvidenceLoopController") as controller_type:
            controller_type.return_value.run.return_value = ([], [], [], [], [], [])

            orchestrator._run_iterative_flow(
                profile=None,
                findings=[],
                scanner_results=[],
                output_dir=None,
                runtime_execute=False,
                llm_available=False,
                mode="research",
            )

        effective_budget = controller_type.call_args.kwargs["budget"]
        self.assertEqual(effective_budget.max_iterations_per_finding, 3)
        self.assertEqual(effective_budget.max_total_iterations, 15)


class RuntimeDockerfileTests(unittest.TestCase):
    def test_compose_policy_blocks_host_escape_features(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            compose = Path(temp_dir) / "compose.yml"
            compose.write_text(
                "services:\n"
                "  target:\n"
                "    image: demo\n"
                "    privileged: true\n"
                "    network_mode: host\n"
                "    volumes:\n"
                "      - /var/run/docker.sock:/var/run/docker.sock\n",
                encoding="utf-8",
            )

            violations = _compose_safety_violations(compose)

            self.assertTrue(any("privileged" in item for item in violations))
            self.assertTrue(any("host networking" in item for item in violations))
            self.assertTrue(any("Docker socket" in item for item in violations))

    def test_runtime_writable_paths_are_confined_to_app(self) -> None:
        paths = _runtime_writable_paths({
            "writable_paths": ["/app/runtime", "/etc", "/app/../etc", "/app/runtime"],
        })
        self.assertEqual(paths, ["/app/runtime"])

    def test_pyproject_source_is_copied_before_install(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "pyproject.toml").write_text("[build-system]\nrequires=[]\n", encoding="utf-8")
            profile = RepositoryProfile(
                root=root,
                languages={"Python": 1},
                dependency_files=["pyproject.toml"],
                source_files=[],
                runtime={"kind": "python", "port": 8000, "start_command": "python app.py"},
            )

            dockerfile = _render_dockerfile(profile)

            self.assertLess(dockerfile.index("COPY . /app"), dockerfile.index("pip install --no-cache-dir ."))

    def test_go_startup_wait_allows_first_compile(self) -> None:
        executor = RuntimeProbeExecutor(timeout_seconds=240, health_wait_seconds=120)

        self.assertEqual(executor._startup_wait_seconds({"kind": "go"}), 600)
        self.assertEqual(executor._startup_wait_seconds({"kind": "python"}), 120)

    def test_runtime_probe_finding_limit_has_safe_default(self) -> None:
        self.assertEqual(RuntimeProbeExecutor().max_probe_findings, 20)
        self.assertEqual(RuntimeProbeExecutor(max_probe_findings=3).max_probe_findings, 3)

    def test_service_readiness_requires_an_http_response(self) -> None:
        self.assertTrue(_is_http_response(200))
        self.assertTrue(_is_http_response(404))
        self.assertFalse(_is_http_response("error"))
        self.assertFalse(_is_http_response(None))

    def test_process_timeout_is_reported_without_aborting_cleanup(self) -> None:
        started = time.monotonic()
        result = _run_process(
            [sys.executable, "-c", "import time; print('partial', flush=True); time.sleep(5)"],
            1,
        )

        self.assertEqual(result.returncode, 124)
        self.assertIn("partial", result.stdout)
        self.assertIn("timed out", result.stderr)
        self.assertLess(time.monotonic() - started, 4)


class ExperimentMetricTests(unittest.TestCase):
    @staticmethod
    def _metrics_module():
        script = Path(__file__).resolve().parents[1] / "experiments" / "compute_metrics.py"
        spec = importlib.util.spec_from_file_location("experiment_metrics", script)
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module

    def test_runtime_metrics_parse_event_list(self) -> None:
        module = self._metrics_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            runtime = root / "flask" / "runtime"
            runtime.mkdir(parents=True)
            (runtime / "runtime-execution.json").write_text(json.dumps([
                {"step": "docker-build", "returncode": 0},
                {"step": "docker-run", "returncode": 0},
                {"step": "wait-port", "ready": True},
                {"step": "wait-service-health", "ready": True},
                {"step": "health-check", "status": 404},
                {"step": "http-probe", "status": 404},
                {"step": "docker-logs", "returncode": 0},
                {"step": "docker-rm", "returncode": 0},
            ]), encoding="utf-8")

            metrics = module.compute_runtime3_metrics(root)

            self.assertEqual(metrics["per_project"]["flask"]["status"], "verified_reachable")
            self.assertTrue(metrics["per_project"]["flask"]["container_cleanup_success"])


class BaselineRunnerSafetyTests(unittest.TestCase):
    def test_baseline_runner_contains_no_hardcoded_api_key(self) -> None:
        script = (
            Path(__file__).resolve().parents[1] / "scripts" / "run_all_baselines.py"
        ).read_text(encoding="utf-8")

        self.assertIsNone(re.search(r"sk-[A-Za-z0-9_-]{20,}", script))
        self.assertIn('os.environ.get("DEEPSEEK_API_KEY", "")', script)

    def test_prompt_emulation_requires_explicit_noncomparable_opt_in(self) -> None:
        script = (
            Path(__file__).resolve().parents[1] / "scripts" / "run_all_baselines.py"
        ).read_text(encoding="utf-8")

        self.assertIn("--allow-noncomparable-emulation", script)
        self.assertIn("not an official baseline execution", script)


if __name__ == "__main__":
    unittest.main()
