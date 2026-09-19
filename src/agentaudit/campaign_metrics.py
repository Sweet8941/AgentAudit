from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


def aggregate_campaign_metrics(campaign_dir: Path) -> dict[str, Any]:
    reports = _load_target_reports(campaign_dir)
    node_statuses: Counter[str] = Counter()
    decisions: Counter[str] = Counter()
    estimated_costs: Counter[str] = Counter()
    action_types: Counter[str] = Counter()
    role_calls: Counter[str] = Counter()
    graph_coverages: list[float] = []
    initial_coverages: list[float] = []
    rewards: list[float] = []
    coverage_gains: list[float] = []
    search_rewards: list[float] = []
    search_coverages: list[float] = []
    search_iterations: list[int] = []
    search_depths: list[int] = []
    graph_count = ledger_entries = action_count = 0
    search_runs = converged = llm_calls = 0
    llm_cost_cny = 0.0

    for report in reports:
        graphs = _dict_items(report.get("evidence_graphs"))
        graph_count += len(graphs)
        for graph in graphs:
            decisions[str(graph.get("decision") or "Unknown")] += 1
            graph_coverages.append(_number(graph.get("coverage")))
            for node in _dict_items(graph.get("nodes")):
                node_statuses[str(node.get("status") or "Unknown")] += 1

        ledger_entries += len(_dict_items(report.get("evidence_ledger")))
        iterations = _dict_items(report.get("iterations"))
        action_count += len(iterations)
        first_coverage_by_finding: dict[str, float] = {}
        for iteration in iterations:
            finding_id = str(iteration.get("finding_id") or "report-default")
            first_coverage_by_finding.setdefault(
                finding_id,
                _number(iteration.get("coverage_before")),
            )
            cost = str(iteration.get("estimated_cost") or "unknown")
            action = str(iteration.get("action_type") or "unknown")
            estimated_costs[cost] += 1
            action_types[action] += 1
            before = _number(iteration.get("coverage_before"))
            after = _number(iteration.get("coverage_after"))
            coverage_gains.append(after - before)
            rewards.append(_number(iteration.get("reward")))
        initial_coverages.extend(first_coverage_by_finding.values())

        searches = _dict_items(report.get("search_results"))
        search_runs += len(searches)
        for search in searches:
            converged += int(bool(search.get("converged")))
            search_rewards.append(_number(search.get("best_reward")))
            search_coverages.append(_number(search.get("best_coverage")))
            search_iterations.append(int(_number(search.get("iterations"))))
            search_depths.append(len(search.get("best_path") or []))

        budget = report.get("llm_budget") or {}
        if isinstance(budget, dict):
            llm_calls += int(_number(budget.get("total_calls")))
            llm_cost_cny += _number(budget.get("total_cost_cny"))
            for role, values in (budget.get("by_role") or {}).items():
                if isinstance(values, dict):
                    role_calls[str(role)] += int(_number(values.get("calls")))

    return {
        "source_reports": len(reports),
        "evidence_obligation_graph": {
            "graphs": graph_count,
            "ledger_entries": ledger_entries,
            "node_statuses": dict(node_statuses),
            "decisions": dict(decisions),
            "initial_coverage_average": _average(initial_coverages),
            "final_coverage_average": _average(graph_coverages),
            "coverage_gain_average": round(
                _average(graph_coverages) - _average(initial_coverages),
                4,
            ),
        },
        "cost_aware_path": {
            "actions": action_count,
            "action_types": dict(action_types),
            "estimated_costs": dict(estimated_costs),
            "coverage_gain_average": _average(coverage_gains),
            "reward_average": _average(rewards),
            "llm_calls": llm_calls,
            "llm_cost_cny": round(llm_cost_cny, 4),
        },
        "limited_depth_search": {
            "strategy": "mcts",
            "runs": search_runs,
            "converged": converged,
            "not_converged": search_runs - converged,
            "max_depth": max(search_depths, default=0),
            "average_depth": _average(search_depths),
            "max_iterations": max(search_iterations, default=0),
            "best_reward_average": _average(search_rewards),
            "best_coverage_average": _average(search_coverages),
        },
        "multi_agent": {
            "strategy": "Auditor -> Critic -> Judge",
            "role_calls": dict(role_calls),
        },
    }


def _load_target_reports(campaign_dir: Path) -> list[dict[str, Any]]:
    reports: list[dict[str, Any]] = []
    for path in sorted(campaign_dir.glob("targets/*/audit-report.json")):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(payload, dict):
            reports.append(payload)
    return reports


def _dict_items(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, dict)]


def _number(value: Any) -> float:
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def _average(values: list[float] | list[int]) -> float:
    if not values:
        return 0.0
    return round(sum(values) / len(values), 4)
