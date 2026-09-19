"""Tests for the FastAPI-based API module."""
import json
import tempfile
from pathlib import Path

import pytest

from agentaudit.api_fastapi import (
    CampaignBudgetUpdateRequest,
    CampaignCreateRequest,
    ScanRequest,
    TaskStatusResponse,
    HealthResponse,
    ToolStatusResponse,
    _TaskState,
    _create_task,
    _now,
    create_app,
)
from agentaudit.campaign_manager import CampaignManager
from agentaudit.campaign_models import CampaignState
from agentaudit.budget import LLMBudgetLedger


class TestPydanticModels:
    def test_deep5_campaign_defaults(self):
        request = CampaignCreateRequest(preset="deep5")

        assert request.budget_soft_cny == 40.0
        assert request.budget_hard_cny == 50.0
        assert request.llm_profile == "deepseek"
        assert request.llm_rounds == 3
        assert request.llm_top_n == 5
        assert request.mode == "research"

    def test_campaign_budget_request_rejects_inverted_limits(self):
        with pytest.raises(Exception):
            CampaignBudgetUpdateRequest(
                budget_soft_cny=60,
                budget_hard_cny=50,
            )

    def test_scan_request_defaults(self):
        req = ScanRequest(target="/tmp/test")
        assert req.target == "/tmp/test"
        assert req.mode == "standard"
        assert req.review is True
        assert req.use_llm is False
        assert req.budget_hard_cny == 10.0

    def test_scan_request_rejects_inverted_budget(self):
        with pytest.raises(Exception):
            ScanRequest(target="/tmp/test", budget_soft_cny=9, budget_hard_cny=8)

    def test_create_task_preserves_false_validation(self):
        with tempfile.TemporaryDirectory() as td:
            task = _create_task({"target": "/tmp/test", "do_validate": False}, Path(td))
            assert task.do_validate is False

    def test_scan_request_validation(self):
        with pytest.raises(Exception):
            ScanRequest(target="")

    def test_health_response(self):
        resp = HealthResponse(status="ok", time=_now())
        assert resp.status == "ok"

    def test_task_status_response(self):
        resp = TaskStatusResponse(
            task_id="abc123",
            status="queued",
            created_at=_now(),
            updated_at=_now(),
            target="/tmp/test",
            output_dir="/tmp/out",
        )
        assert resp.task_id == "abc123"


class TestFastAPIApp:
    @pytest.fixture
    def client(self):
        from fastapi.testclient import TestClient
        with tempfile.TemporaryDirectory() as td:
            app = create_app(Path(td))
            with TestClient(app) as c:
                yield c

    def test_health_endpoint(self, client):
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "time" in data

    def test_frontend_endpoint(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert "AgentAudit 控制台" in response.text
        assert "/api/tasks" in response.text
        assert "/api/experiments/runs" in response.text
        assert "实验报告" in response.text
        assert 'font: 16px/1.55' in response.text
        assert 'max-width: none' in response.text
        assert 'width: 100%' in response.text
        assert '<option value="deepseek">DeepSeek 官方 API</option>' in response.text
        assert '<option value="aihubmix">AIHubMix</option>' not in response.text

    def test_tools_status_endpoint(self, client):
        response = client.get("/api/tools/status")
        assert response.status_code == 200
        data = response.json()
        assert "tools" in data
        assert "llm_profiles" in data
        assert "deepseek" in data["llm_profiles"]
        assert "aihubmix" not in data["llm_profiles"]

    def test_list_tasks_empty(self, client):
        response = client.get("/api/tasks")
        assert response.status_code == 200
        data = response.json()
        assert "tasks" in data

    def test_create_task_validation(self, client):
        response = client.post("/api/tasks", json={})
        assert response.status_code == 422

    def test_get_nonexistent_task(self, client):
        response = client.get("/api/tasks/nonexistent")
        assert response.status_code == 404

    def test_get_nonexistent_report(self, client):
        response = client.get("/api/tasks/nonexistent/report/json")
        assert response.status_code == 404

    def test_experiment_runs_are_discoverable_and_reports_are_served(self):
        from fastapi.testclient import TestClient
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            run_dir = root / "experiments" / "results" / "llm-20" / "demo-run"
            run_dir.mkdir(parents=True)
            (run_dir / "batch-report.json").write_text(
                json.dumps({
                    "generated_at": "2026-07-16T00:00:00+00:00",
                    "total_targets": 20,
                    "scanned_targets": 20,
                    "failed_targets": 0,
                    "total_findings": 42,
                    "llm_budget": {"total_calls": 60, "total_cost_cny": 1.25},
                }),
                encoding="utf-8",
            )
            (run_dir / "batch-report.html").write_text("<h1>demo experiment</h1>", encoding="utf-8")
            app = create_app(root / "reports" / "api", project_root=root)
            with TestClient(app) as client:
                response = client.get("/api/experiments/runs")
                assert response.status_code == 200
                runs = response.json()["runs"]
                assert len(runs) == 1
                assert runs[0]["run_id"] == "llm-20/demo-run"
                assert runs[0]["reports"]["html"].endswith("/files/batch-report.html")
                report = client.get("/api/experiments/runs/llm-20/demo-run/report/html")
                assert report.status_code == 200
                assert "demo experiment" in report.text

    def test_campaign_endpoints_persist_state_events_and_reports(self):
        from fastapi.testclient import TestClient

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            workdir = root / "reports" / "api"
            manager = CampaignManager(workdir / "campaigns", root)
            campaign = CampaignState.new_deep5(
                "deep5-test",
                str(root / "targets" / "evaluation-deep-5-pairs.json"),
                [f"target-{index}" for index in range(10)],
            )
            manager.store.create(campaign)
            report = manager.store.campaign_dir(campaign.campaign_id) / "batch-report.json"
            report.write_text('{"status":"partial"}', encoding="utf-8")
            campaign.reports["json"] = str(report)
            target_report = (
                manager.store.campaign_dir(campaign.campaign_id)
                / "targets"
                / campaign.targets[0].slug
                / "report"
                / "audit-report.json"
            )
            target_report.parent.mkdir(parents=True)
            target_report.write_text('{"findings":[]}', encoding="utf-8")
            campaign.targets[0].reports["json"] = str(target_report)
            campaign.current_target = campaign.targets[0].slug
            child_events = (
                manager.store.campaign_dir(campaign.campaign_id)
                / "targets"
                / campaign.targets[0].slug
                / "events.jsonl"
            )
            child_events.write_text(
                "2026-07-16T00:00:00+00:00 evidence-agent:updated coverage=0.8\n",
                encoding="utf-8",
            )
            manager.store.save(campaign)
            manager.store.append_event(
                campaign.campaign_id,
                {
                    "source": "mcts",
                    "event": "completed",
                    "stage": "SEARCH",
                    "detail": "reward=0.5",
                    "metrics": {"reward": 0.5},
                },
            )

            app = create_app(workdir, project_root=root, campaign_manager=manager)
            with TestClient(app) as client:
                listing = client.get("/api/campaigns")
                assert listing.status_code == 200
                assert listing.json()["campaigns"][0]["campaign_id"] == "deep5-test"

                detail = client.get("/api/campaigns/deep5-test")
                assert detail.status_code == 200
                assert len(detail.json()["targets"]) == 10

                events = client.get("/api/campaigns/deep5-test/events")
                assert events.status_code == 200
                assert events.json()["events"][0]["stage"] == "SEARCH"
                assert events.json()["next_offset"] == 1
                assert any(
                    item["stage"] == "EVIDENCE"
                    and item["target"] == campaign.targets[0].slug
                    for item in events.json()["events"]
                )

                batch_report = client.get("/api/campaigns/deep5-test/reports/json")
                assert batch_report.status_code == 200
                assert batch_report.json()["status"] == "partial"

                child_report = client.get(
                    f"/api/campaigns/deep5-test/targets/{campaign.targets[0].slug}/reports/json"
                )
                assert child_report.status_code == 200
                assert child_report.json()["findings"] == []

                traversal = client.get(
                    "/api/campaigns/deep5-test/reports/../../../../.env"
                )
                assert traversal.status_code == 404

    def test_campaign_budget_cannot_be_decreased(self):
        from fastapi.testclient import TestClient

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            workdir = root / "reports" / "api"
            manager = CampaignManager(workdir / "campaigns", root)
            campaign = CampaignState.new_deep5(
                "deep5-test",
                "manifest.json",
                [f"target-{index}" for index in range(10)],
            )
            manager.store.create(campaign)
            app = create_app(workdir, project_root=root, campaign_manager=manager)

            with TestClient(app) as client:
                response = client.patch(
                    "/api/campaigns/deep5-test/budget",
                    json={"budget_soft_cny": 30, "budget_hard_cny": 45},
                )

            assert response.status_code == 400

    def test_campaign_detail_reads_live_cost_from_shared_ledger(self):
        from fastapi.testclient import TestClient

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            workdir = root / "reports" / "api"
            manager = CampaignManager(workdir / "campaigns", root)
            campaign = CampaignState.new_deep5(
                "deep5-test",
                "manifest.json",
                [f"target-{index}" for index in range(10)],
            )
            manager.store.create(campaign)
            campaign_dir = manager.store.campaign_dir(campaign.campaign_id)
            ledger = LLMBudgetLedger(
                40,
                50,
                campaign_dir / "llm-campaign-usage.jsonl",
                limits_path=campaign_dir / "budget-limits.json",
            )
            ledger.record_call(
                role="deepseek:auditor",
                model="deepseek-v4-pro",
                input_tokens=1000,
                output_tokens=1000,
                duration_seconds=1,
            )
            app = create_app(workdir, project_root=root, campaign_manager=manager)

            with TestClient(app) as client:
                detail = client.get("/api/campaigns/deep5-test")
                listing = client.get("/api/campaigns")

            assert detail.json()["budget_spent_cny"] == ledger.total_cost_cny
            assert listing.json()["campaigns"][0]["budget_spent_cny"] == ledger.total_cost_cny
