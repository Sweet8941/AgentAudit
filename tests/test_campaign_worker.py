from __future__ import annotations

import json
import os

import agentaudit.campaign_worker as campaign_worker
from agentaudit.batch import BatchRunResult, BatchTargetResult
from agentaudit.campaign_models import CampaignState
from agentaudit.campaign_store import CampaignStore
from agentaudit.campaign_worker import run_campaign_worker


def _seed_campaign(tmp_path, target_names=None):
    campaigns_root = tmp_path / "campaigns"
    store = CampaignStore(campaigns_root)
    campaign = CampaignState.new_deep5(
        "deep5-test",
        "targets/evaluation-deep-5-pairs.json",
        target_names or ["first target", "second target"],
    )
    store.create(campaign)
    return store, campaign, campaigns_root / campaign.campaign_id


def _batch_result(output_dir, target_results=None):
    results = target_results or []
    return BatchRunResult(
        generated_at="2026-07-16T12:00:00Z",
        manifest_path="targets/evaluation-deep-5-pairs.json",
        output_dir=str(output_dir),
        total_targets=2,
        scanned_targets=sum(item.status == "scanned" for item in results),
        skipped_targets=sum(item.status == "skipped" for item in results),
        failed_targets=sum(item.status == "failed" for item in results),
        total_findings=sum(item.findings for item in results),
        severity_counts={},
        scanner_status_counts={},
        target_results=results,
        llm_budget={"total_calls": 3, "total_cost_cny": 0.25},
    )


def test_worker_forces_all_roles_to_deepseek(tmp_path, monkeypatch):
    store, campaign, campaign_dir = _seed_campaign(tmp_path, ["first target"])
    captured = {}
    monkeypatch.setenv("DEEPSEEK_MAX_TOKENS", "1200")

    monkeypatch.setattr(campaign_worker, "_preflight_campaign", lambda state, root: None)

    def fake_run_batch(**kwargs):
        captured.update(kwargs)
        result = BatchTargetResult(
            name="first target",
            status="scanned",
            message="done",
            url="",
            local_path="first target",
            findings=2,
            evidence_graphs=2,
        )
        kwargs["on_target_start"](type("Target", (), {"name": "first target"})())
        kwargs["on_target_result"](result)
        return _batch_result(kwargs["output_dir"], [result])

    monkeypatch.setattr(campaign_worker, "run_batch", fake_run_batch)

    exit_code = run_campaign_worker(campaign_dir, tmp_path)
    restored = store.load(campaign.campaign_id)

    assert exit_code == 0
    assert os.environ["AGENTAUDIT_LLM_PROFILE"] == "deepseek"
    assert os.environ["AGENTAUDIT_LLM_AUDITOR_PROFILE"] == "deepseek"
    assert os.environ["AGENTAUDIT_LLM_CRITIC_PROFILE"] == "deepseek"
    assert os.environ["AGENTAUDIT_LLM_JUDGE_PROFILE"] == "deepseek"
    assert os.environ["AGENTAUDIT_LLM_AUDITOR_MODEL"] == "deepseek-v4-pro"
    assert os.environ["AGENTAUDIT_LLM_CRITIC_MODEL"] == "deepseek-v4-pro"
    assert os.environ["AGENTAUDIT_LLM_JUDGE_MODEL"] == "deepseek-v4-pro"
    assert os.environ["AGENTAUDIT_LLM_AUDITOR_BASE_URL"] == "https://api.deepseek.com"
    assert os.environ["AGENTAUDIT_LLM_CRITIC_BASE_URL"] == "https://api.deepseek.com"
    assert os.environ["AGENTAUDIT_LLM_JUDGE_BASE_URL"] == "https://api.deepseek.com"
    assert os.environ["AGENTAUDIT_LLM_AUDITOR_MAX_TOKENS"] == "2400"
    assert os.environ["AGENTAUDIT_LLM_CRITIC_MAX_TOKENS"] == "2400"
    assert os.environ["AGENTAUDIT_LLM_JUDGE_MAX_TOKENS"] == "2400"
    assert captured["budget_soft"] == 40
    assert captured["budget_hard"] == 50
    assert captured["runtime_execute"] is True
    assert captured["budget_limits_path"] == campaign_dir / "budget-limits.json"
    assert restored is not None
    assert restored.status == "completed"
    assert restored.completed_targets == 1
    assert restored.budget_spent_cny == 0.25


def test_worker_marks_interrupted_but_keeps_completed_targets(tmp_path, monkeypatch):
    store, campaign, campaign_dir = _seed_campaign(
        tmp_path,
        ["completed target", "next target"],
    )
    campaign.targets[0].status = "completed"
    store.save(campaign)

    monkeypatch.setattr(campaign_worker, "_preflight_campaign", lambda state, root: None)

    def fail_batch(**kwargs):
        raise RuntimeError("worker boom")

    monkeypatch.setattr(campaign_worker, "run_batch", fail_batch)

    exit_code = run_campaign_worker(campaign_dir, tmp_path)
    restored = store.load(campaign.campaign_id)

    assert exit_code == 1
    assert restored is not None
    assert restored.status == "interrupted"
    assert restored.targets[0].status == "completed"
    assert restored.targets[1].status == "pending"
    assert "worker boom" in restored.message


def test_worker_completion_message_uses_campaign_total_after_resume(tmp_path, monkeypatch):
    store, campaign, campaign_dir = _seed_campaign(
        tmp_path,
        ["completed target", "next target"],
    )
    campaign.targets[0].status = "completed"
    store.save(campaign)
    monkeypatch.setattr(campaign_worker, "_preflight_campaign", lambda state, root: None)

    def fake_run_batch(**kwargs):
        assert kwargs["completed_target_slugs"] == {"completed-target"}
        result = BatchTargetResult(
            name="next target",
            status="scanned",
            message="done",
            url="",
            local_path="next target",
            findings=2,
            evidence_graphs=2,
        )
        kwargs["on_target_start"](type("Target", (), {"name": "next target"})())
        kwargs["on_target_result"](result)
        return _batch_result(kwargs["output_dir"], [result])

    monkeypatch.setattr(campaign_worker, "run_batch", fake_run_batch)

    assert run_campaign_worker(campaign_dir, tmp_path) == 0
    restored = store.load(campaign.campaign_id)

    assert restored is not None
    assert restored.completed_targets == 2
    assert restored.message == "Campaign completed: 2 target(s) scanned."


def test_worker_honors_pause_request_at_target_boundary(tmp_path, monkeypatch):
    store, campaign, campaign_dir = _seed_campaign(tmp_path, ["first target"])
    monkeypatch.setattr(campaign_worker, "_preflight_campaign", lambda state, root: None)

    def fake_run_batch(**kwargs):
        state = store.load(campaign.campaign_id)
        assert state is not None
        state.pause_requested = True
        store.save(state)
        assert kwargs["should_pause"]() is True
        return _batch_result(kwargs["output_dir"])

    monkeypatch.setattr(campaign_worker, "run_batch", fake_run_batch)

    assert run_campaign_worker(campaign_dir, tmp_path) == 0
    restored = store.load(campaign.campaign_id)
    assert restored is not None
    assert restored.status == "paused"
