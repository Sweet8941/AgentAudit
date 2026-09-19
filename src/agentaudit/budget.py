"""LLM budget ledger for tracking and enforcing API spending limits."""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


PRICING_PER_MILLION_TOKENS: dict[str, dict[str, float]] = {
    "astron-code-latest": {"input": 0.0, "output": 0.0},
    "xopglm51": {"input": 0.0, "output": 0.0},
    # SiliconFlow list price, CNY per million tokens (cache discounts are not
    # available in every provider usage response, so the ledger stays conservative).
    "deepseek-ai/DeepSeek-V4-Pro": {"input": 12.0, "output": 24.0},
    "deepseek-ai/DeepSeek-V4-Flash": {"input": 1.0, "output": 2.0},
    # DeepSeek official API list price, CNY per million non-cached tokens.
    "deepseek-v4-pro": {"input": 3.0, "output": 6.0},
    "deepseek-v4-flash": {"input": 1.0, "output": 2.0},
    "Qwen/Qwen3.5-397B-A17B": {"input": 1.5, "output": 6.0},
    "gpt-4o-mini": {"input": 0.8, "output": 2.4},
    "claude-sonnet-4-5": {"input": 21.0, "output": 105.0},
}

CNY_PER_DOLLAR = 7.2


@dataclass
class LLMCallRecord:
    role: str
    model: str
    input_tokens: int
    output_tokens: int
    duration_seconds: float
    cost_cny: float
    retries: int = 0
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> dict[str, Any]:
        return {
            "role": self.role,
            "model": self.model,
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "duration_seconds": round(self.duration_seconds, 2),
            "cost_cny": round(self.cost_cny, 4),
            "retries": self.retries,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "LLMCallRecord":
        """Restore a persisted record for a campaign-wide budget ledger."""
        return cls(
            role=str(data.get("role") or "unknown"),
            model=str(data.get("model") or "unknown"),
            input_tokens=int(data.get("input_tokens") or 0),
            output_tokens=int(data.get("output_tokens") or 0),
            duration_seconds=float(data.get("duration_seconds") or 0.0),
            cost_cny=float(data.get("cost_cny") or 0.0),
            retries=int(data.get("retries") or 0),
            timestamp=float(data.get("timestamp") or time.time()),
        )


class LLMBudgetLedger:
    """Tracks LLM API costs and enforces budget limits."""

    def __init__(
        self,
        soft_limit_cny: float = 120.0,
        hard_limit_cny: float = 150.0,
        log_path: Path | None = None,
        load_existing: bool = True,
        limits_path: Path | None = None,
    ) -> None:
        self.soft_limit_cny = soft_limit_cny
        self.hard_limit_cny = hard_limit_cny
        self.log_path = log_path
        self.limits_path = limits_path
        self._calls: list[LLMCallRecord] = []
        self._total_cost_cny: float = 0.0
        if self.log_path is not None and load_existing:
            self._load_existing_log()
        self.refresh_limits()

    def update_limits(self, soft_limit_cny: float, hard_limit_cny: float) -> None:
        self.refresh_limits()
        soft = float(soft_limit_cny)
        hard = float(hard_limit_cny)
        if soft < self.soft_limit_cny or hard < self.hard_limit_cny:
            raise ValueError("Budget limits cannot decrease during a campaign.")
        if soft > hard:
            raise ValueError("Soft limit cannot exceed hard limit.")
        if hard < self.total_cost_cny:
            raise ValueError("Hard limit cannot be lower than spent cost.")
        self.soft_limit_cny = soft
        self.hard_limit_cny = hard
        if self.limits_path is not None:
            _atomic_write_json(
                self.limits_path,
                {
                    "soft_limit_cny": self.soft_limit_cny,
                    "hard_limit_cny": self.hard_limit_cny,
                },
            )

    def refresh_limits(self) -> None:
        if self.limits_path is None or not self.limits_path.exists():
            return
        try:
            data = json.loads(self.limits_path.read_text(encoding="utf-8"))
            soft = float(data["soft_limit_cny"])
            hard = float(data["hard_limit_cny"])
        except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
            return
        if soft > hard or hard < self.total_cost_cny:
            return
        if soft < self.soft_limit_cny or hard < self.hard_limit_cny:
            return
        self.soft_limit_cny = soft
        self.hard_limit_cny = hard

    def record_call(
        self,
        role: str,
        model: str,
        input_tokens: int,
        output_tokens: int,
        duration_seconds: float,
        retries: int = 0,
    ) -> LLMCallRecord:
        cost = self._estimate_cost(model, input_tokens, output_tokens)
        record = LLMCallRecord(
            role=role,
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            duration_seconds=duration_seconds,
            cost_cny=cost,
            retries=retries,
        )
        self._calls.append(record)
        self._total_cost_cny += cost
        if self.log_path is not None:
            self._write_log(record)
        return record

    def can_afford(
        self,
        model: str,
        estimated_input_tokens: int,
        estimated_output_tokens: int = 0,
    ) -> bool:
        self.refresh_limits()
        if self.is_hard_limit_reached:
            return False
        estimated_cost = self._estimate_cost(model, estimated_input_tokens, estimated_output_tokens)
        return (self._total_cost_cny + estimated_cost) <= self.hard_limit_cny

    @property
    def total_cost_cny(self) -> float:
        return round(self._total_cost_cny, 4)

    @property
    def is_hard_limit_reached(self) -> bool:
        self.refresh_limits()
        return self._total_cost_cny >= self.hard_limit_cny

    @property
    def is_soft_limit_reached(self) -> bool:
        self.refresh_limits()
        return self._total_cost_cny >= self.soft_limit_cny

    @property
    def total_calls(self) -> int:
        return len(self._calls)

    @property
    def total_input_tokens(self) -> int:
        return sum(call.input_tokens for call in self._calls)

    @property
    def total_output_tokens(self) -> int:
        return sum(call.output_tokens for call in self._calls)

    def summary(self) -> dict[str, Any]:
        self.refresh_limits()
        by_model: dict[str, dict[str, Any]] = {}
        for call in self._calls:
            if call.model not in by_model:
                by_model[call.model] = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_cny": 0.0}
            entry = by_model[call.model]
            entry["calls"] += 1
            entry["input_tokens"] += call.input_tokens
            entry["output_tokens"] += call.output_tokens
            entry["cost_cny"] = round(entry["cost_cny"] + call.cost_cny, 4)

        by_role: dict[str, dict[str, Any]] = {}
        for call in self._calls:
            if call.role not in by_role:
                by_role[call.role] = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_cny": 0.0}
            entry = by_role[call.role]
            entry["calls"] += 1
            entry["input_tokens"] += call.input_tokens
            entry["output_tokens"] += call.output_tokens
            entry["cost_cny"] = round(entry["cost_cny"] + call.cost_cny, 4)

        return {
            "total_calls": self.total_calls,
            "total_cost_cny": self.total_cost_cny,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "soft_limit_cny": self.soft_limit_cny,
            "hard_limit_cny": self.hard_limit_cny,
            "soft_limit_reached": self.is_soft_limit_reached,
            "hard_limit_reached": self.is_hard_limit_reached,
            "by_model": by_model,
            "by_role": by_role,
        }

    def _estimate_cost(self, model: str, input_tokens: int, output_tokens: int) -> float:
        pricing = PRICING_PER_MILLION_TOKENS.get(model, {"input": 3.0, "output": 12.0})
        input_cost = (input_tokens / 1_000_000) * pricing.get("input", 3.0)
        output_cost = (output_tokens / 1_000_000) * pricing.get("output", 12.0)
        return round(input_cost + output_cost, 4)

    def _write_log(self, record: LLMCallRecord) -> None:
        try:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")
        except OSError:
            pass

    def _load_existing_log(self) -> None:
        """Seed the ledger from a JSONL campaign log without trusting malformed rows."""
        if self.log_path is None or not self.log_path.exists():
            return
        try:
            for line in self.log_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                if not line.strip():
                    continue
                try:
                    record = LLMCallRecord.from_dict(json.loads(line))
                except (TypeError, ValueError, json.JSONDecodeError):
                    continue
                self._calls.append(record)
                self._total_cost_cny += record.cost_cny
        except OSError:
            return


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    temporary.replace(path)
