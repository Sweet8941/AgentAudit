from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from agentaudit.config import LLMConfig


class LLMError(RuntimeError):
    pass


@dataclass(frozen=True)
class LLMResponse:
    content: str
    model: str
    usage: dict[str, Any]


class OpenAICompatibleClient:
    def __init__(self, config: LLMConfig, budget_ledger: Any = None) -> None:
        self.config = config
        self.budget_ledger = budget_ledger

    def chat_json(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        if not self.config.is_ready:
            raise LLMError("LLM configuration is incomplete.")

        if self.budget_ledger is not None and self.budget_ledger.is_hard_limit_reached:
            raise LLMError(f"Hard budget limit reached: ¥{self.budget_ledger.total_cost_cny}")

        if self.budget_ledger is not None:
            # Character count is deliberately conservative for Chinese/code prompts;
            # reserve the configured maximum output before starting a paid request.
            estimated_input = len(system_prompt) + len(user_prompt)
            if not self.budget_ledger.can_afford(
                self.config.model,
                estimated_input,
                self.config.max_tokens,
            ):
                raise LLMError(
                    f"Insufficient budget for {self.config.model}: "
                    f"¥{self.budget_ledger.total_cost_cny} / ¥{self.budget_ledger.hard_limit_cny}"
                )

        body = self._build_body(system_prompt, user_prompt, json_mode=True)
        try:
            return self._post_chat_completion(body)
        except LLMError as exc:
            if "response_format" not in str(exc):
                raise
            fallback_body = self._build_body(system_prompt, user_prompt, json_mode=False)
            return self._post_chat_completion(fallback_body)

    def _build_body(self, system_prompt: str, user_prompt: str, json_mode: bool) -> dict[str, Any]:
        body: dict[str, Any] = {
            "model": self.config.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }
        if json_mode:
            body["response_format"] = {"type": "json_object"}
        if self.config.profile.split(":", 1)[0] == "deepseek":
            # DeepSeek's OpenAI-compatible API uses a different thinking switch.
            body["thinking"] = {"type": "enabled" if self.config.enable_thinking else "disabled"}
        else:
            if self.config.enable_thinking:
                body["enable_thinking"] = True
            if self.config.thinking_budget is not None:
                body["thinking_budget"] = self.config.thinking_budget
        return body

    def _post_chat_completion(self, body: dict[str, Any]) -> LLMResponse:
        data = json.dumps(body).encode("utf-8")
        request = urllib.request.Request(
            self._chat_completions_url(),
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
            },
        )

        try:
            with urllib.request.urlopen(request, timeout=self.config.timeout_seconds) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="ignore")
            raise LLMError(f"LLM HTTP {exc.code}: {detail[:500]}") from exc
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise LLMError(f"LLM request failed: {exc}") from exc

        try:
            message = payload["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise LLMError("LLM response does not contain choices[0].message.content.") from exc

        usage = payload.get("usage", {})
        if self.budget_ledger is not None:
            input_tokens = int(usage.get("prompt_tokens", 0))
            output_tokens = int(usage.get("completion_tokens", 0))
            self.budget_ledger.record_call(
                role=getattr(self.config, "profile", "unknown"),
                model=str(payload.get("model", self.config.model)),
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                duration_seconds=0.0,
            )

        return LLMResponse(
            content=message,
            model=str(payload.get("model", self.config.model)),
            usage=usage,
        )

    def _chat_completions_url(self) -> str:
        base = self.config.base_url.rstrip("/")
        if base.endswith("/chat/completions"):
            return base
        return f"{base}/chat/completions"
