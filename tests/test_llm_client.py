from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.config import LLMConfig
from agentaudit.budget import LLMBudgetLedger
from agentaudit.llm import LLMError, LLMResponse, OpenAICompatibleClient


class RetryingClient(OpenAICompatibleClient):
    def __init__(self) -> None:
        super().__init__(
            LLMConfig(
                profile="test",
                provider="openai-compatible",
                base_url="https://example.test/v1",
                api_key="test",
                model="test-model",
                enabled=True,
            )
        )
        self.bodies = []

    def _post_chat_completion(self, body):
        self.bodies.append(body)
        if "response_format" in body:
            raise LLMError("unsupported parameter: response_format")
        return LLMResponse(content='{"status":"ok"}', model="test-model", usage={})


class LLMClientTests(unittest.TestCase):
    def test_deepseek_uses_its_thinking_parameter(self) -> None:
        config = LLMConfig(
            profile="deepseek:judge",
            provider="openai-compatible",
            base_url="https://api.deepseek.com",
            api_key="test",
            model="deepseek-v4-pro",
            enable_thinking=False,
            enabled=True,
        )
        body = OpenAICompatibleClient(config)._build_body("system", "user", json_mode=True)

        self.assertEqual(body["thinking"], {"type": "disabled"})
        self.assertNotIn("enable_thinking", body)

    def test_chat_json_retries_without_response_format_when_unsupported(self) -> None:
        client = RetryingClient()

        response = client.chat_json("system", "user")

        self.assertEqual(response.content, '{"status":"ok"}')
        self.assertEqual(len(client.bodies), 2)
        self.assertIn("response_format", client.bodies[0])
        self.assertNotIn("response_format", client.bodies[1])

    def test_hard_budget_limit_blocks_request(self) -> None:
        ledger = LLMBudgetLedger(soft_limit_cny=0.01, hard_limit_cny=0.01)
        ledger.record_call("auditor", "deepseek-ai/DeepSeek-V4-Pro", 100000, 10000, 1.0)
        self.assertTrue(ledger.is_hard_limit_reached)

        config = LLMConfig(
            profile="test",
            provider="openai-compatible",
            base_url="https://example.test/v1",
            api_key="test",
            model="test-model",
            enabled=True,
        )
        client = OpenAICompatibleClient(config, budget_ledger=ledger)
        with self.assertRaises(LLMError) as ctx:
            client.chat_json("system", "user")
        self.assertIn("Hard budget limit", str(ctx.exception))

    def test_soft_limit_stops_critic_but_not_auditor(self) -> None:
        ledger = LLMBudgetLedger(soft_limit_cny=0.001, hard_limit_cny=1.0)
        ledger.record_call("auditor", "deepseek-ai/DeepSeek-V4-Pro", 5000, 500, 0.01)
        self.assertTrue(ledger.is_soft_limit_reached)
        self.assertFalse(ledger.is_hard_limit_reached)

    def test_budget_summary_includes_model_breakdown(self) -> None:
        ledger = LLMBudgetLedger(soft_limit_cny=120.0, hard_limit_cny=150.0)
        ledger.record_call("auditor", "astron-code-latest", 1000, 100, 0.5)
        ledger.record_call("critic", "deepseek-ai/DeepSeek-V4-Pro", 2000, 200, 0.5)

        summary = ledger.summary()
        self.assertEqual(summary["total_calls"], 2)
        self.assertIn("astron-code-latest", summary["by_model"])
        self.assertIn("deepseek-ai/DeepSeek-V4-Pro", summary["by_model"])
        self.assertIn("auditor", summary["by_role"])
        self.assertIn("critic", summary["by_role"])


if __name__ == "__main__":
    unittest.main()
