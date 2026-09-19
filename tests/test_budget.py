from __future__ import annotations

import json

import pytest

from agentaudit.budget import LLMBudgetLedger


def test_budget_limits_can_only_increase(tmp_path):
    limits = tmp_path / "budget-limits.json"
    ledger = LLMBudgetLedger(
        40,
        50,
        tmp_path / "usage.jsonl",
        limits_path=limits,
    )

    ledger.update_limits(45, 60)

    assert ledger.soft_limit_cny == 45
    assert ledger.hard_limit_cny == 60
    assert json.loads(limits.read_text(encoding="utf-8")) == {
        "soft_limit_cny": 45.0,
        "hard_limit_cny": 60.0,
    }

    with pytest.raises(ValueError, match="cannot decrease"):
        ledger.update_limits(40, 55)


def test_external_limit_file_is_reloaded_before_affordability_check(tmp_path):
    limits = tmp_path / "budget-limits.json"
    limits.write_text(
        json.dumps({"soft_limit_cny": 40, "hard_limit_cny": 50}),
        encoding="utf-8",
    )
    ledger = LLMBudgetLedger(
        40,
        50,
        tmp_path / "usage.jsonl",
        limits_path=limits,
    )
    limits.write_text(
        json.dumps({"soft_limit_cny": 50, "hard_limit_cny": 70}),
        encoding="utf-8",
    )

    assert ledger.can_afford("deepseek-v4-pro", 1000, 1000)
    assert ledger.soft_limit_cny == 50
    assert ledger.hard_limit_cny == 70


def test_budget_rejects_hard_limit_below_spent_cost(tmp_path):
    ledger = LLMBudgetLedger(
        0.0001,
        1,
        tmp_path / "usage.jsonl",
        limits_path=tmp_path / "budget-limits.json",
    )
    ledger.record_call(
        role="deepseek:judge",
        model="deepseek-v4-pro",
        input_tokens=1_000_000,
        output_tokens=0,
        duration_seconds=1,
    )

    with pytest.raises(ValueError, match="spent cost"):
        ledger.update_limits(1.5, 2)
