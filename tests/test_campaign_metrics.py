import json

from agentaudit.batch import BatchRunResult, write_batch_reports
from agentaudit.campaign_metrics import aggregate_campaign_metrics


def test_campaign_metrics_aggregate_only_real_report_artifacts(tmp_path):
    first = tmp_path / "targets" / "vulnerable" / "audit-report.json"
    first.parent.mkdir(parents=True)
    first.write_text(
        json.dumps(
            {
                "evidence_graphs": [
                    {
                        "decision": "Verified",
                        "coverage": 0.9,
                        "nodes": [
                            {"status": "Supported"},
                            {"status": "Refuted"},
                            {"status": "Unknown"},
                        ],
                    }
                ],
                "evidence_ledger": [{"cost": "low"}, {"cost": "high"}],
                "iterations": [
                    {
                        "action_type": "ast_analysis",
                        "estimated_cost": "low",
                        "coverage_before": 0.2,
                        "coverage_after": 0.6,
                        "reward": 0.4,
                    },
                    {
                        "action_type": "llm_multi_round",
                        "estimated_cost": "high",
                        "coverage_before": 0.6,
                        "coverage_after": 0.9,
                        "reward": 0.3,
                    },
                ],
                "search_results": [
                    {
                        "converged": True,
                        "best_reward": 0.8,
                        "best_coverage": 0.9,
                        "iterations": 4,
                        "best_path": [{"action_type": "ast_analysis"}],
                    }
                ],
                "llm_budget": {
                    "total_calls": 3,
                    "total_cost_cny": 0.5,
                    "by_role": {"auditor": {"calls": 1}, "critic": {"calls": 1}, "judge": {"calls": 1}},
                },
            }
        ),
        encoding="utf-8",
    )

    metrics = aggregate_campaign_metrics(tmp_path)

    assert metrics["source_reports"] == 1
    assert metrics["evidence_obligation_graph"]["graphs"] == 1
    assert metrics["evidence_obligation_graph"]["node_statuses"] == {
        "Supported": 1,
        "Refuted": 1,
        "Unknown": 1,
    }
    assert metrics["evidence_obligation_graph"]["initial_coverage_average"] == 0.2
    assert metrics["evidence_obligation_graph"]["final_coverage_average"] == 0.9
    assert metrics["cost_aware_path"]["actions"] == 2
    assert metrics["cost_aware_path"]["estimated_costs"] == {"low": 1, "high": 1}
    assert metrics["cost_aware_path"]["llm_calls"] == 3
    assert metrics["limited_depth_search"]["runs"] == 1
    assert metrics["limited_depth_search"]["converged"] == 1
    assert metrics["limited_depth_search"]["max_depth"] == 1
    assert metrics["multi_agent"]["role_calls"] == {
        "auditor": 1,
        "critic": 1,
        "judge": 1,
    }


def test_campaign_metrics_are_empty_when_no_target_report_exists(tmp_path):
    metrics = aggregate_campaign_metrics(tmp_path)

    assert metrics["source_reports"] == 0
    assert metrics["evidence_obligation_graph"]["graphs"] == 0
    assert metrics["cost_aware_path"]["actions"] == 0
    assert metrics["limited_depth_search"]["runs"] == 0


def test_batch_reports_embed_campaign_innovation_metrics(tmp_path):
    report = tmp_path / "targets" / "sample" / "audit-report.json"
    report.parent.mkdir(parents=True)
    report.write_text(
        json.dumps(
            {
                "evidence_graphs": [{"decision": "Verified", "coverage": 1.0, "nodes": []}],
                "evidence_ledger": [],
                "iterations": [{"action_type": "ast_analysis", "reward": 1.0}],
                "search_results": [{"converged": True, "best_path": [], "iterations": 1}],
                "llm_budget": {},
            }
        ),
        encoding="utf-8",
    )
    result = BatchRunResult(
        generated_at="2026-07-16T00:00:00+00:00",
        manifest_path="targets.json",
        output_dir=str(tmp_path),
        total_targets=1,
        scanned_targets=1,
        skipped_targets=0,
        failed_targets=0,
        total_findings=1,
        severity_counts={},
        scanner_status_counts={},
        target_results=[],
        llm_budget={},
    )

    write_batch_reports(result, tmp_path)

    payload = json.loads((tmp_path / "batch-report.json").read_text(encoding="utf-8"))
    assert payload["innovation_metrics"]["evidence_obligation_graph"]["graphs"] == 1
    assert "证据义务图驱动验证" in (tmp_path / "batch-report.md").read_text(encoding="utf-8")
    assert "有限深度 MCTS" in (tmp_path / "batch-report.html").read_text(encoding="utf-8")
