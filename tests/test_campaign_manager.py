from __future__ import annotations

import json
import subprocess
import sys

import pytest

import agentaudit.campaign_manager as campaign_manager
from agentaudit.campaign_manager import CampaignManager


def _manifest(tmp_path, count=10):
    path = tmp_path / "targets.json"
    path.write_text(
        json.dumps(
            {
                "targets": [
                    {"name": f"target-{index}", "local_path": f"target-{index}"}
                    for index in range(count)
                ]
            }
        ),
        encoding="utf-8",
    )
    return path


def test_manager_creates_deep5_parent_with_ten_children(tmp_path):
    manager = CampaignManager(tmp_path / "campaigns", tmp_path)
    state = manager.create_deep5(_manifest(tmp_path))

    assert state.status == "queued"
    assert len(state.targets) == 10
    assert state.budget_soft_cny == 40
    assert state.budget_hard_cny == 50


def test_manager_spawns_python_module_worker(tmp_path):
    captured = {}

    class FakeProcess:
        pid = 4242

    def fake_popen(command, **kwargs):
        captured["command"] = command
        captured["kwargs"] = kwargs
        return FakeProcess()

    manager = CampaignManager(
        tmp_path / "campaigns",
        tmp_path,
        popen_factory=fake_popen,
    )
    state = manager.create_deep5(_manifest(tmp_path))

    started = manager.start(state.campaign_id)

    assert captured["command"][:3] == [sys.executable, "-m", "agentaudit"]
    assert "campaign-worker" in captured["command"]
    assert captured["kwargs"]["stdin"] is subprocess.DEVNULL
    assert captured["kwargs"]["stdout"].name.endswith("worker-stdout.log")
    assert captured["kwargs"]["stderr"].name.endswith("worker-stderr.log")
    assert started.worker_pid == 4242
    assert started.status == "queued"


def test_manager_budget_can_only_increase(tmp_path):
    manager = CampaignManager(tmp_path / "campaigns", tmp_path)
    state = manager.create_deep5(_manifest(tmp_path))

    updated = manager.increase_budget(state.campaign_id, 50, 70)

    assert updated.budget_soft_cny == 50
    assert updated.budget_hard_cny == 70
    limits = json.loads(
        (
            tmp_path
            / "campaigns"
            / state.campaign_id
            / "budget-limits.json"
        ).read_text(encoding="utf-8")
    )
    assert limits["hard_limit_cny"] == 70

    with pytest.raises(ValueError, match="cannot decrease"):
        manager.increase_budget(state.campaign_id, 45, 65)


def test_reconcile_marks_missing_worker_interrupted(tmp_path, monkeypatch):
    manager = CampaignManager(tmp_path / "campaigns", tmp_path)
    state = manager.create_deep5(_manifest(tmp_path))
    state.status = "running"
    state.worker_pid = 999999
    manager.store.save(state)
    monkeypatch.setattr(campaign_manager, "_pid_is_running", lambda pid: False)

    manager.reconcile()
    restored = manager.store.load(state.campaign_id)

    assert restored is not None
    assert restored.status == "interrupted"
