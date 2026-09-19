from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.agents.review import (
    HeuristicReviewAgent,
    LLMReviewAgent,
    MultiAgentLLMReviewAgent,
    build_finding_context,
    build_llm_review_prompt,
    normalize_verdict,
    parse_llm_review,
)
from agentaudit.config import LLMConfig
from agentaudit.models import Finding
from agentaudit.repository import analyze_repository
from agentaudit.scanners.rules import RuleBasedScanner


class VerdictNormalizationTests(unittest.TestCase):
    def test_likely_false_positive_normalizes_to_false_positive(self) -> None:
        self.assertEqual(normalize_verdict("likely_false_positive"), "false_positive")

    def test_likely_fp_normalizes_to_false_positive(self) -> None:
        self.assertEqual(normalize_verdict("likely_fp"), "false_positive")

    def test_fp_normalizes_to_false_positive(self) -> None:
        self.assertEqual(normalize_verdict("fp"), "false_positive")

    def test_unknown_normalizes_to_needs_manual_review(self) -> None:
        self.assertEqual(normalize_verdict("unknown"), "needs_manual_review")

    def test_uncertain_normalizes_to_needs_manual_review(self) -> None:
        self.assertEqual(normalize_verdict("uncertain"), "needs_manual_review")

    def test_true_positive_normalizes_to_likely_true_positive(self) -> None:
        self.assertEqual(normalize_verdict("true_positive"), "likely_true_positive")

    def test_tp_normalizes_to_likely_true_positive(self) -> None:
        self.assertEqual(normalize_verdict("tp"), "likely_true_positive")

    def test_valid_verdicts_pass_through(self) -> None:
        self.assertEqual(normalize_verdict("likely_true_positive"), "likely_true_positive")
        self.assertEqual(normalize_verdict("false_positive"), "false_positive")
        self.assertEqual(normalize_verdict("needs_manual_review"), "needs_manual_review")

    def test_unrecognized_verdict_defaults_to_needs_manual_review(self) -> None:
        self.assertEqual(normalize_verdict("maybe_buggy"), "needs_manual_review")

    def test_parse_llm_review_normalizes_likely_false_positive(self) -> None:
        finding = Finding(
            finding_id="test-001",
            title="test",
            category="SQL Injection",
            severity="High",
            confidence="Medium",
            file_path="app.py",
            line=1,
            snippet="query",
            evidence="test",
            recommendation="test",
            scanner="test",
        )
        json_content = json.dumps({
            "verdict": "likely_false_positive",
            "confidence": "Low",
            "rationale": "Not exploitable.",
            "evidence_chain": ["No external input"],
            "validation_plan": ["Check input source"],
            "false_positive_notes": ["Input is hardcoded"],
            "risk_adjustment": "Downgrade to Low",
        })
        review = parse_llm_review(finding, json_content, "test-reviewer")
        self.assertEqual(review.verdict, "false_positive")
        self.assertEqual(review.finding_id, "test-001")

    def test_parse_llm_review_accepts_string_for_list_fields(self) -> None:
        finding = Finding(
            finding_id="test-string-fields",
            title="test",
            category="SQL Injection",
            severity="High",
            confidence="Medium",
            file_path="app.py",
            line=1,
            snippet="query",
            evidence="test",
            recommendation="test",
            scanner="test",
        )
        json_content = json.dumps({
            "verdict": "likely_true_positive",
            "confidence": "High",
            "rationale": "External input reaches the query.",
            "evidence_chain": "Request parameter reaches execute().",
            "validation_plan": "Exercise the endpoint with a harmless input.",
            "false_positive_notes": "No sanitizer appears on this path.",
            "risk_adjustment": "Keep High",
        })

        review = parse_llm_review(finding, json_content, "test-reviewer")

        self.assertEqual(review.evidence_chain, ["Request parameter reaches execute()."])
        self.assertEqual(review.validation_plan, ["Exercise the endpoint with a harmless input."])
        self.assertEqual(review.false_positive_notes, ["No sanitizer appears on this path."])

    def test_parse_llm_review_defaults_empty_risk_adjustment(self) -> None:
        finding = Finding(
            finding_id="test-empty-risk-adjustment",
            title="test",
            category="Supply Chain",
            severity="Medium",
            confidence="Medium",
            file_path=".github/workflows/ci.yml",
            line=1,
            snippet="uses: actions/checkout@v4",
            evidence="Mutable action tag.",
            recommendation="Pin the action to a commit SHA.",
            scanner="semgrep",
        )
        json_content = json.dumps({
            "verdict": "needs_manual_review",
            "confidence": "Medium",
            "rationale": "The tag is mutable, but exploitation depends on upstream compromise.",
            "evidence_chain": ["The workflow uses a mutable action tag."],
            "validation_plan": ["Resolve and pin the current action commit SHA."],
            "false_positive_notes": ["Repository policy may already monitor tag movement."],
            "risk_adjustment": "",
        })

        review = parse_llm_review(finding, json_content, "test-reviewer")

        self.assertEqual(review.risk_adjustment, "No severity adjustment proposed.")


class ReviewAgentTests(unittest.TestCase):
    def test_soft_budget_does_not_skip_critic_and_judge(self) -> None:
        response_content = json.dumps({
            "verdict": "needs_manual_review",
            "confidence": "Medium",
            "rationale": "Evidence remains incomplete.",
            "evidence_chain": ["Candidate location exists"],
            "validation_plan": ["Trace the source to the sink"],
            "false_positive_notes": ["Reachability is not confirmed"],
            "risk_adjustment": "Keep Medium",
        })
        calls = {"critic": 0, "judge": 0}

        class FakeClient:
            def __init__(self, role: str):
                self.role = role

            def chat_json(self, system_prompt, user_prompt):
                calls[self.role] += 1
                return type(
                    "Resp",
                    (),
                    {"content": response_content, "model": f"{self.role}-model", "usage": {}},
                )()

        class SoftLimitLedger:
            is_soft_limit_reached = True
            total_cost_cny = 40.0

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "import os\ndef ping(host):\n    return os.system('ping ' + host)\n",
                encoding="utf-8",
            )
            profile = analyze_repository(root)
            finding = RuleBasedScanner().scan(profile).findings[0]
            config = LLMConfig(
                profile="deepseek",
                provider="openai-compatible",
                base_url="https://api.deepseek.com",
                api_key="test",
                model="deepseek-v4-pro",
                enabled=True,
            )
            base_agent = LLMReviewAgent(
                config,
                client=type(
                    "AuditorClient",
                    (),
                    {
                        "chat_json": lambda self, system_prompt, user_prompt: type(
                            "Resp",
                            (),
                            {
                                "content": response_content,
                                "model": "auditor-model",
                                "usage": {},
                            },
                        )()
                    },
                )(),
            )
            agent = MultiAgentLLMReviewAgent(
                config,
                rounds=1,
                base_agent=base_agent,
                critic_client=FakeClient("critic"),
                judge_client=FakeClient("judge"),
                budget_ledger=SoftLimitLedger(),
            )

            review = agent.review(profile, [finding])[0]

        self.assertEqual(calls, {"critic": 1, "judge": 1})
        self.assertNotIn("auditor-only-soft-limit", review.reviewer)

    def test_review_agent_generates_validation_plan(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "\n".join(
                    [
                        "import os",
                        "def ping(host):",
                        "    return os.system('ping ' + host)",
                    ]
                ),
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            findings = RuleBasedScanner().scan(profile).findings
            reviews = HeuristicReviewAgent().review(profile, findings)

            self.assertEqual(len(reviews), 1)
            self.assertEqual(reviews[0].verdict, "likely_true_positive")
            self.assertTrue(reviews[0].validation_plan)

    def test_llm_prompt_contains_context_and_output_contract(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("TOKEN = 'demo_secret_token_12345'\n", encoding="utf-8")

            profile = analyze_repository(root)
            finding = RuleBasedScanner().scan(profile).findings[0]
            context = build_finding_context(profile, finding)
            prompt = build_llm_review_prompt(profile, context)

            self.assertIn("TOKEN", prompt)
            self.assertIn("请只输出 JSON", prompt)
            self.assertIn(finding.finding_id, finding.to_dict()["finding_id"])

    def test_llm_review_agent_parses_json_response(self) -> None:
        class FakeClient:
            def chat_json(self, system_prompt: str, user_prompt: str):
                class Response:
                    content = """
                    {
                      "verdict": "likely_true_positive",
                      "confidence": "High",
                      "rationale": "命令参数来自外部输入并进入 shell 调用。",
                      "evidence_chain": ["发现 os.system 调用", "参数通过字符串拼接进入命令"],
                      "validation_plan": ["在本地沙箱构造无害 payload", "改为参数数组后复扫"],
                      "false_positive_notes": [],
                      "risk_adjustment": "保持 High"
                    }
                    """
                    model = "fake-model"
                    usage = {}

                return Response()

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "\n".join(
                    [
                        "import os",
                        "def ping(host):",
                        "    return os.system('ping ' + host)",
                    ]
                ),
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            finding = RuleBasedScanner().scan(profile).findings[0]
            agent = LLMReviewAgent(
                LLMConfig(
                    profile="test",
                    provider="openai-compatible",
                    base_url="https://example.test/v1",
                    api_key="test",
                    model="fake-model",
                    enabled=True,
                ),
                client=FakeClient(),
            )

            review = agent.review(profile, [finding])[0]

            self.assertEqual(review.reviewer, "llm-review-agent:fake-model")
            self.assertEqual(review.verdict, "likely_true_positive")
            self.assertIn("os.system", " ".join(review.evidence_chain))
            self.assertEqual(review.false_positive_notes, ["暂未发现明显误报条件。"])

    def test_multi_agent_llm_critic_returns_likely_false_positive_does_not_fallback(self) -> None:
        """Critic returning 'likely_false_positive' should be normalized to 'false_positive'
        and the judge should still be called, not trigger fallback."""
        auditor_response = json.dumps({
            "verdict": "likely_true_positive",
            "confidence": "High",
            "rationale": "External input reaches dangerous sink.",
            "evidence_chain": ["User input in request param", "Reaches os.system"],
            "validation_plan": ["Construct harmless payload"],
            "false_positive_notes": [],
            "risk_adjustment": "Keep High",
        })
        critic_response = json.dumps({
            "verdict": "likely_false_positive",
            "confidence": "Medium",
            "rationale": "Input is sanitized before reaching sink.",
            "evidence_chain": ["Sanitizer check found"],
            "validation_plan": ["Verify sanitizer coverage"],
            "false_positive_notes": ["Sanitizer may cover this path"],
            "risk_adjustment": "Downgrade to Medium",
        })
        judge_response = json.dumps({
            "verdict": "needs_manual_review",
            "confidence": "Medium",
            "rationale": "Conflicting evidence; needs manual verification.",
            "evidence_chain": ["Auditor found input path", "Critic found sanitizer"],
            "validation_plan": ["Manual code review of sanitizer"],
            "false_positive_notes": ["Sanitizer may be incomplete"],
            "risk_adjustment": "Medium pending review",
        })

        call_count = {"auditor": 0, "critic": 0, "judge": 0}

        class FakeAuditorClient:
            def chat_json(self, system_prompt, user_prompt):
                call_count["auditor"] += 1
                resp = type("Resp", (), {"content": auditor_response, "model": "auditor-model", "usage": {}})()
                return resp

        class FakeCriticClient:
            def chat_json(self, system_prompt, user_prompt):
                call_count["critic"] += 1
                resp = type("Resp", (), {"content": critic_response, "model": "critic-model", "usage": {}})()
                return resp

        class FakeJudgeClient:
            def chat_json(self, system_prompt, user_prompt):
                call_count["judge"] += 1
                resp = type("Resp", (), {"content": judge_response, "model": "judge-model", "usage": {}})()
                return resp

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "\n".join([
                    "import os",
                    "def ping(host):",
                    "    return os.system('ping ' + host)",
                ]),
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            finding = RuleBasedScanner().scan(profile).findings[0]

            config = LLMConfig(
                profile="test",
                provider="openai-compatible",
                base_url="https://example.test/v1",
                api_key="test",
                model="test-model",
                enabled=True,
            )

            base_agent = LLMReviewAgent(config, client=FakeAuditorClient())
            agent = MultiAgentLLMReviewAgent(
                auditor_config=config,
                rounds=1,
                base_agent=base_agent,
                critic_client=FakeCriticClient(),
                judge_client=FakeJudgeClient(),
            )

            review = agent.review_one(profile, finding)

            # Judge must have been called
            self.assertEqual(call_count["judge"], 1, "Judge should be called even when critic returns likely_false_positive")
            self.assertEqual(call_count["critic"], 1, "Critic should be called for a one-cycle multi-agent review")
            # Reviewer field should contain all three roles, not fallback
            self.assertNotIn("fallback", review.reviewer, "Should not fallback when critic verdict is normalizable")
            self.assertIn("auditor", review.reviewer)
            self.assertIn("critic", review.reviewer)
            self.assertIn("judge", review.reviewer)
            self.assertIn("rounds=1", review.reviewer)
            # The judge's verdict should be the final one (normalized)
            self.assertEqual(review.verdict, "needs_manual_review")
            # Evidence chain should contain all three rounds
            self.assertTrue(any("第一轮" in e for e in review.evidence_chain))
            self.assertTrue(any("第二轮" in e for e in review.evidence_chain))

            # More than one cycle must make additional real Critic/Judge calls,
            # rather than only changing the value printed in the report.
            agent.rounds = 2
            repeated_review = agent.review_one(profile, finding)
            self.assertEqual(call_count["critic"], 3)
            self.assertEqual(call_count["judge"], 3)
            self.assertIn("rounds=2", repeated_review.reviewer)


if __name__ == "__main__":
    unittest.main()
