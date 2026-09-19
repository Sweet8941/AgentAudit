from __future__ import annotations

import json

from agentaudit.campaign_models import CampaignState
from agentaudit.campaign_store import CampaignStore, parse_progress_line


def test_campaign_store_creates_parent_and_ten_children(tmp_path):
    store = CampaignStore(tmp_path)
    campaign = CampaignState.new_deep5(
        campaign_id="deep5-test",
        manifest_path="targets/evaluation-deep-5-pairs.json",
        target_names=[f"target-{index}" for index in range(10)],
    )

    store.create(campaign)
    restored = store.load("deep5-test")

    assert restored is not None
    assert restored.status == "queued"
    assert len(restored.targets) == 10
    assert restored.budget_soft_cny == 40
    assert restored.budget_hard_cny == 50
    assert restored.llm_profile == "deepseek"
    assert restored.llm_rounds == 3
    assert restored.llm_top_n == 5


def test_atomic_save_never_leaves_temporary_state_file(tmp_path):
    store = CampaignStore(tmp_path)
    campaign = CampaignState.new_deep5("deep5-test", "manifest.json", ["target"])
    store.create(campaign)
    campaign.status = "running"
    store.save(campaign)

    state_path = tmp_path / "deep5-test" / "state.json"
    assert json.loads(state_path.read_text(encoding="utf-8"))["status"] == "running"
    assert not list((tmp_path / "deep5-test").glob("*.tmp"))


def test_campaign_events_are_read_incrementally(tmp_path):
    store = CampaignStore(tmp_path)
    campaign = CampaignState.new_deep5("deep5-test", "manifest.json", ["target"])
    store.create(campaign)
    store.append_event(
        "deep5-test",
        {
            "timestamp": "2026-07-16T12:00:00Z",
            "source": "scanner-agent",
            "event": "started",
            "stage": "SCANNING",
            "detail": "Semgrep started.",
        },
    )
    store.append_event(
        "deep5-test",
        {
            "timestamp": "2026-07-16T12:00:01Z",
            "source": "scanner-agent",
            "event": "completed",
            "stage": "SCANNING",
            "detail": "Semgrep completed.",
        },
    )

    first, offset = store.read_events("deep5-test", offset=0, limit=1)
    second, next_offset = store.read_events("deep5-test", offset=offset)

    assert [item["event"] for item in first] == ["started"]
    assert [item["event"] for item in second] == ["completed"]
    assert next_offset == 2


def test_parse_plain_progress_line_normalizes_mcts_event():
    event = parse_progress_line(
        "2026-07-16T20:19:54 mcts:completed finding-1: not converged, "
        "reward=-0.5, coverage=0.33, path=['ast_analysis'].",
        campaign_id="deep5-test",
        target="django-vulnerable",
    )

    assert event["campaign_id"] == "deep5-test"
    assert event["target"] == "django-vulnerable"
    assert event["source"] == "mcts"
    assert event["event"] == "completed"
    assert event["stage"] == "SEARCH"
    assert event["metrics"]["reward"] == -0.5
    assert event["metrics"]["coverage"] == 0.33
    assert event["metrics"]["converged"] is False


def test_parse_structured_progress_line_preserves_metrics():
    event = parse_progress_line(
        json.dumps(
            {
                "timestamp": "2026-07-16T12:00:00Z",
                "source": "evidence-planner",
                "event": "completed",
                "stage": "EVIDENCE",
                "detail": "coverage increased",
                "metrics": {"coverage_before": 0.33, "coverage_after": 0.5},
            }
        ),
        campaign_id="deep5-test",
        target="express-vulnerable",
    )

    assert event["campaign_id"] == "deep5-test"
    assert event["target"] == "express-vulnerable"
    assert event["metrics"]["coverage_after"] == 0.5
