from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field, fields, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from agentaudit.agents.orchestrator import OrchestratorAgent
from agentaudit.agents.review import create_review_agent
from agentaudit.budget import LLMBudgetLedger
from agentaudit.campaign_metrics import aggregate_campaign_metrics
from agentaudit.modes import resolve_mode
from agentaudit.repo_fetcher import resolve_repository_target
from agentaudit.report import write_audit_result
from agentaudit.progress import FileProgress


@dataclass(frozen=True)
class BatchTarget:
    name: str
    url: str = ""
    local_path: str = ""
    primary_language: str = ""
    category: str = ""
    notes: str = ""


@dataclass(frozen=True)
class BatchTargetResult:
    name: str
    status: str
    message: str
    url: str
    local_path: str
    report_dir: str = ""
    json_report: str = ""
    markdown_report: str = ""
    html_report: str = ""
    source_files: int = 0
    findings: int = 0
    reviews: int = 0
    validations: int = 0
    scanner_statuses: dict[str, str] = field(default_factory=dict)
    scanner_findings: dict[str, int] = field(default_factory=dict)
    severity_counts: dict[str, int] = field(default_factory=dict)
    evidence_graphs: int = 0
    evidence_iterations: int = 0
    search_runs: int = 0
    verified_or_confirmed: int = 0
    agent_steps: list[dict[str, Any]] = field(default_factory=list)
    llm_calls: int = 0
    llm_cost_cny: float = 0.0


@dataclass(frozen=True)
class BatchRunResult:
    generated_at: str
    manifest_path: str
    output_dir: str
    total_targets: int
    scanned_targets: int
    skipped_targets: int
    failed_targets: int
    total_findings: int
    severity_counts: dict[str, int]
    scanner_status_counts: dict[str, int]
    target_results: list[BatchTargetResult]
    llm_budget: dict[str, Any] = field(default_factory=dict)


def load_targets(manifest_path: Path) -> list[BatchTarget]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    raw_targets = manifest.get("targets", manifest)
    if not isinstance(raw_targets, list):
        raise ValueError("Target manifest must be a list or an object with a 'targets' list.")

    targets: list[BatchTarget] = []
    for item in raw_targets:
        if not isinstance(item, dict):
            raise ValueError("Each target entry must be an object.")
        name = str(item.get("name") or "").strip()
        if not name:
            raise ValueError("Each target entry must include a non-empty name.")
        targets.append(
            BatchTarget(
                name=name,
                url=str(item.get("url") or "").strip(),
                local_path=str(item.get("local_path") or "").strip(),
                primary_language=str(item.get("primary_language") or "").strip(),
                category=str(item.get("category") or "").strip(),
                notes=str(item.get("notes") or "").strip(),
            )
        )
    return targets


def run_batch(
    manifest_path: Path,
    output_dir: Path,
    scanner_names: list[str] | None = None,
    review: bool = False,
    validate: bool = False,
    runtime_execute: bool = False,
    limit: int | None = None,
    use_llm: bool = False,
    llm_profile: str | None = None,
    llm_rounds: int = 1,
    llm_top_n: int = 10,
    budget_soft: float = 120.0,
    budget_hard: float = 150.0,
    budget_ledger_path: Path | None = None,
    mode: str = "standard",
    budget_iterations: int | None = None,
    budget_total: int | None = None,
    search_mode: str | None = None,
    completed_target_slugs: set[str] | None = None,
    should_pause: Callable[[], bool] | None = None,
    on_target_start: Callable[[BatchTarget], None] | None = None,
    on_target_result: Callable[[BatchTargetResult], None] | None = None,
    budget_limits_path: Path | None = None,
) -> BatchRunResult:
    targets = load_targets(manifest_path)
    if limit is not None:
        targets = targets[: max(0, limit)]
    total_targets = len(targets)
    output_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = budget_ledger_path or output_dir / "llm-campaign-usage.jsonl"
    llm_budget_ledger = LLMBudgetLedger(
        soft_limit_cny=budget_soft,
        hard_limit_cny=budget_hard,
        log_path=ledger_path,
        limits_path=budget_limits_path,
    )

    completed = completed_target_slugs or set()
    results: list[BatchTargetResult] = []
    for target in targets:
        slug = _slugify(target.name)
        resumed_target = slug in completed
        if resumed_target:
            result = _load_target_result(output_dir, slug, target)
            if result is None:
                result = BatchTargetResult(
                    name=target.name,
                    status="skipped",
                    message="Target already completed in an earlier campaign segment.",
                    url=target.url,
                    local_path=target.local_path,
                    report_dir=str(output_dir / "targets" / slug),
                )
        else:
            if on_target_start is not None:
                on_target_start(target)
            result = _run_target(
                target,
                manifest_path,
                output_dir,
                scanner_names,
                review,
                validate,
                runtime_execute,
                use_llm,
                llm_profile,
                llm_rounds,
                llm_top_n,
                llm_budget_ledger,
                mode,
                budget_iterations,
                budget_total,
                search_mode,
            )
        results.append(result)
        _write_target_result(output_dir, result)
        partial = _build_batch_result(
            manifest_path=manifest_path,
            output_dir=output_dir,
            total_targets=total_targets,
            results=results,
            llm_budget=llm_budget_ledger.summary(),
        )
        write_batch_reports(partial, output_dir)
        if (
            not resumed_target
            and on_target_result is not None
            and result.status != "skipped"
        ):
            on_target_result(result)
        if (
            not resumed_target
            and result.status != "skipped"
            and should_pause is not None
            and should_pause()
        ):
            break

    batch_result = _build_batch_result(
        manifest_path=manifest_path,
        output_dir=output_dir,
        total_targets=total_targets,
        results=results,
        llm_budget=llm_budget_ledger.summary(),
    )
    write_batch_reports(batch_result, output_dir)
    return batch_result


def _build_batch_result(
    manifest_path: Path,
    output_dir: Path,
    total_targets: int,
    results: list[BatchTargetResult],
    llm_budget: dict[str, Any],
) -> BatchRunResult:
    return BatchRunResult(
        generated_at=datetime.now(timezone.utc).isoformat(),
        manifest_path=str(manifest_path),
        output_dir=str(output_dir),
        total_targets=total_targets,
        scanned_targets=sum(1 for result in results if result.status == "scanned"),
        skipped_targets=sum(1 for result in results if result.status == "skipped"),
        failed_targets=sum(1 for result in results if result.status == "failed"),
        total_findings=sum(result.findings for result in results),
        severity_counts=_sum_severity_counts(results),
        scanner_status_counts=_sum_scanner_statuses(results),
        target_results=results,
        llm_budget=llm_budget,
    )


def _write_target_result(output_dir: Path, result: BatchTargetResult) -> None:
    path = output_dir / "targets" / _slugify(result.name) / "target-result.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(asdict(result), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _load_target_result(
    output_dir: Path,
    slug: str,
    target: BatchTarget,
) -> BatchTargetResult | None:
    path = output_dir / "targets" / slug / "target-result.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = None
    if isinstance(data, dict):
        field_names = {item.name for item in fields(BatchTargetResult)}
        payload = {key: value for key, value in data.items() if key in field_names}
        try:
            result = BatchTargetResult(**payload)
        except TypeError:
            result = None
        if result is not None and result.status == "scanned":
            return result
    return _rebuild_target_result_from_audit(output_dir, slug, target)


def _rebuild_target_result_from_audit(
    output_dir: Path,
    slug: str,
    target: BatchTarget,
) -> BatchTargetResult | None:
    report_dir = output_dir / "targets" / slug
    json_report = report_dir / "audit-report.json"
    try:
        report = json.loads(json_report.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(report, dict):
        return None

    findings = report.get("findings") if isinstance(report.get("findings"), list) else []
    reviews = report.get("reviews") if isinstance(report.get("reviews"), list) else []
    validations = (
        report.get("validations") if isinstance(report.get("validations"), list) else []
    )
    graphs = (
        report.get("evidence_graphs")
        if isinstance(report.get("evidence_graphs"), list)
        else []
    )
    iterations = (
        report.get("iterations") if isinstance(report.get("iterations"), list) else []
    )
    searches = (
        report.get("search_results")
        if isinstance(report.get("search_results"), list)
        else []
    )
    agent_steps = (
        report.get("agent_steps") if isinstance(report.get("agent_steps"), list) else []
    )
    scanner_runs = (
        report.get("scanner_runs")
        if isinstance(report.get("scanner_runs"), list)
        else []
    )
    repository = report.get("repository") if isinstance(report.get("repository"), dict) else {}
    llm_budget = report.get("llm_budget") if isinstance(report.get("llm_budget"), dict) else {}

    severity_counts: dict[str, int] = {}
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        severity = str(finding.get("severity") or "Info")
        severity_counts[severity] = severity_counts.get(severity, 0) + 1

    return BatchTargetResult(
        name=target.name,
        status="scanned",
        message="Scan completed.",
        url=target.url,
        local_path=str(repository.get("root") or target.local_path),
        report_dir=str(report_dir),
        json_report=str(json_report),
        markdown_report=str(report_dir / "audit-report.md"),
        html_report=str(report_dir / "audit-report.html"),
        source_files=int(repository.get("source_file_count") or 0),
        findings=len(findings),
        reviews=len(reviews),
        validations=len(validations),
        scanner_statuses={
            str(row.get("name")): str(row.get("status"))
            for row in scanner_runs
            if isinstance(row, dict) and row.get("name")
        },
        scanner_findings={
            str(row.get("name")): int(row.get("findings_count") or 0)
            for row in scanner_runs
            if isinstance(row, dict) and row.get("name")
        },
        severity_counts=severity_counts,
        evidence_graphs=len(graphs),
        evidence_iterations=len(iterations),
        search_runs=len(searches),
        verified_or_confirmed=sum(
            isinstance(graph, dict)
            and graph.get("decision") in {"Verified", "Confirmed"}
            for graph in graphs
        ),
        agent_steps=[step for step in agent_steps if isinstance(step, dict)],
        llm_calls=int(llm_budget.get("total_calls") or 0),
        llm_cost_cny=float(llm_budget.get("total_cost_cny") or 0.0),
    )


def write_batch_reports(batch_result: BatchRunResult, output_dir: Path) -> None:
    data = _batch_to_dict(batch_result)
    innovation_metrics = aggregate_campaign_metrics(output_dir)
    data["innovation_metrics"] = innovation_metrics
    (output_dir / "batch-report.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (output_dir / "batch-report.md").write_text(
        _render_batch_markdown(batch_result, innovation_metrics),
        encoding="utf-8",
    )
    (output_dir / "batch-report.html").write_text(
        _render_batch_html(batch_result, innovation_metrics),
        encoding="utf-8",
    )


def render_batch_html_from_data(data: dict[str, Any]) -> str:
    """Render current batch UI for both old and new compatible JSON reports."""
    target_field_names = {item.name for item in fields(BatchTargetResult)}
    run_field_names = {item.name for item in fields(BatchRunResult)}
    targets = [
        BatchTargetResult(**{key: value for key, value in item.items() if key in target_field_names})
        for item in data.get("target_results", [])
        if isinstance(item, dict)
    ]
    payload = {key: value for key, value in data.items() if key in run_field_names and key != "target_results"}
    payload["target_results"] = targets
    payload.setdefault("llm_budget", {})
    return _render_batch_html(
        BatchRunResult(**payload),
        data.get("innovation_metrics") or {},
    )


def _run_target(
    target: BatchTarget,
    manifest_path: Path,
    output_dir: Path,
    scanner_names: list[str] | None,
    review: bool,
    validate: bool,
    runtime_execute: bool,
    use_llm: bool,
    llm_profile: str | None,
    llm_rounds: int,
    llm_top_n: int,
    llm_budget_ledger: LLMBudgetLedger,
    mode: str,
    budget_iterations: int | None,
    budget_total: int | None,
    search_mode: str | None,
) -> BatchTargetResult:
    report_dir = output_dir / "targets" / _slugify(target.name)
    progress = FileProgress(report_dir / "events.jsonl")
    progress("batch-agent", "started", f"Starting target {target.name}.")
    try:
        target_path = _resolve_batch_target(target, manifest_path)
        mode_profile = resolve_mode(mode)
        budget = mode_profile.to_budget_config(
            iterations_override=budget_iterations,
            total_override=budget_total,
            search_override=search_mode,
        )
        before_budget = llm_budget_ledger.summary()
        audit = OrchestratorAgent(
            review_agent=create_review_agent(
                use_llm,
                llm_profile,
                llm_rounds,
                llm_top_n,
                budget_ledger=llm_budget_ledger,
            ),
            progress=progress,
            budget=budget,
            reward_log_path=report_dir / "rewards.jsonl" if mode_profile.log_rewards_jsonl else None,
            retriever=_load_batch_retriever() if mode_profile.enable_rag else None,
            checkpoint_dir=report_dir / "checkpoints",
            llm_budget_ledger=llm_budget_ledger,
        ).audit(
            target_path,
            scanner_names=scanner_names,
            mode=mode,
            review=review,
            validate=validate,
            output_dir=report_dir,
            runtime_execute=runtime_execute,
            llm_available=use_llm,
        )
        target_budget = _budget_delta(before_budget, llm_budget_ledger.summary())
        audit = replace(audit, llm_budget=target_budget)
        report_paths = write_audit_result(audit, report_dir)
    except Exception as exc:
        progress("batch-agent", "failed", f"{target.name}: {exc}")
        return BatchTargetResult(
            name=target.name,
            status="failed",
            message=f"Scan failed: {exc}",
            url=target.url,
            local_path=target.local_path,
            report_dir=str(report_dir),
        )

    progress("batch-agent", "completed", f"{target.name} completed with {len(audit.findings)} finding(s).")
    return BatchTargetResult(
        name=target.name,
        status="scanned",
        message="Scan completed.",
        url=target.url,
        local_path=str(target_path),
        report_dir=str(report_dir),
        json_report=str(report_paths.json_path),
        markdown_report=str(report_paths.markdown_path),
        html_report=str(report_paths.html_path),
        source_files=len(audit.profile.source_files),
        findings=len(audit.findings),
        reviews=len(audit.reviews),
        validations=len(audit.validations),
        scanner_statuses={result.name: result.status for result in audit.scanner_results},
        scanner_findings={result.name: len(result.findings) for result in audit.scanner_results},
        severity_counts=_severity_counts(audit.findings),
        evidence_graphs=len(audit.evidence_graphs),
        evidence_iterations=len(audit.iterations),
        search_runs=len(audit.search_results),
        verified_or_confirmed=sum(
            graph.decision in {"Verified", "Confirmed"} for graph in audit.evidence_graphs
        ),
        agent_steps=[step.to_dict() for step in audit.agent_steps],
        llm_calls=int(target_budget.get("total_calls", 0)),
        llm_cost_cny=float(target_budget.get("total_cost_cny", 0.0)),
    )


def _load_batch_retriever():
    """Load the optional local FAISS index used by the single-target CLI path."""
    try:
        from agentaudit.knowledge.faiss_retriever import FaissRetriever, is_available

        index_path = Path(__file__).resolve().parents[2] / "data" / "knowledge" / "index"
        if is_available() and (index_path / "meta.json").exists():
            return FaissRetriever(index_path)
    except Exception:
        pass
    return None


def _budget_delta(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    """Return per-target usage while preserving the campaign limit metadata."""
    result: dict[str, Any] = {
        "total_calls": int(after.get("total_calls", 0)) - int(before.get("total_calls", 0)),
        "total_cost_cny": round(float(after.get("total_cost_cny", 0.0)) - float(before.get("total_cost_cny", 0.0)), 4),
        "total_input_tokens": int(after.get("total_input_tokens", 0)) - int(before.get("total_input_tokens", 0)),
        "total_output_tokens": int(after.get("total_output_tokens", 0)) - int(before.get("total_output_tokens", 0)),
        "soft_limit_cny": after.get("soft_limit_cny", 0.0),
        "hard_limit_cny": after.get("hard_limit_cny", 0.0),
        "soft_limit_reached": after.get("soft_limit_reached", False),
        "hard_limit_reached": after.get("hard_limit_reached", False),
    }
    for grouping in ("by_model", "by_role"):
        result[grouping] = {}
        before_group = before.get(grouping, {}) or {}
        for key, values in (after.get(grouping, {}) or {}).items():
            old = before_group.get(key, {})
            delta = {
                "calls": int(values.get("calls", 0)) - int(old.get("calls", 0)),
                "input_tokens": int(values.get("input_tokens", 0)) - int(old.get("input_tokens", 0)),
                "output_tokens": int(values.get("output_tokens", 0)) - int(old.get("output_tokens", 0)),
                "cost_cny": round(float(values.get("cost_cny", 0.0)) - float(old.get("cost_cny", 0.0)), 4),
            }
            if delta["calls"] > 0:
                result[grouping][key] = delta
    return result


def _resolve_batch_target(target: BatchTarget, manifest_path: Path) -> Path:
    if target.local_path:
        target_path = _resolve_target_path(target.local_path, manifest_path)
        if not target_path.exists():
            raise FileNotFoundError(f"Configured local_path does not exist: {target_path}")
        if not target_path.is_dir():
            raise NotADirectoryError(f"Configured local_path is not a directory: {target_path}")
        return target_path
    if target.url:
        return resolve_repository_target(target.url).path
    raise ValueError("Target must include local_path or url.")


def _merge_validations(first: list[Any], second: list[Any]) -> list[Any]:
    merged = {item.finding_id: item for item in first}
    for item in second:
        current = merged.get(item.finding_id)
        if current is None:
            merged[item.finding_id] = item
            continue
        merged[item.finding_id] = type(current)(
            finding_id=current.finding_id,
            validator=f"{current.validator}+{item.validator}",
            status=_merged_validation_status(current.status, item.status),
            validation_type=f"{current.validation_type}+{item.validation_type}",
            safety_level=current.safety_level,
            summary=f"{current.summary} {item.summary}",
            evidence=[*current.evidence, *item.evidence],
            steps=[*current.steps, *item.steps],
            artifacts=[*current.artifacts, *item.artifacts],
            payloads=[*current.payloads, *item.payloads],
            limitations=[*current.limitations, *item.limitations],
        )
    return list(merged.values())


def _merged_validation_status(current_status: str, next_status: str) -> str:
    if "verified" in {current_status, next_status}:
        return "verified"
    if "failed" in {current_status, next_status}:
        return "failed"
    rank = {"completed": 5, "reachable": 4, "attempted": 3, "prepared": 2, "skipped": 1}
    a = rank.get(current_status, -1)
    b = rank.get(next_status, -1)
    if a < 0 and b < 0:
        return "prepared"
    return current_status if a >= b else next_status


def _resolve_target_path(local_path: str, manifest_path: Path) -> Path:
    path = Path(local_path).expanduser()
    if path.is_absolute():
        return path.resolve()
    return (manifest_path.parent / path).resolve()


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip().lower()).strip("-")
    return slug or "target"


def _batch_to_dict(batch_result: BatchRunResult) -> dict[str, Any]:
    data = asdict(batch_result)
    data["target_results"] = [asdict(result) for result in batch_result.target_results]
    return data


def _severity_counts(findings: list[Any]) -> dict[str, int]:
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0, "Info": 0}
    for finding in findings:
        counts[finding.severity] = counts.get(finding.severity, 0) + 1
    return counts


def _sum_severity_counts(results: list[BatchTargetResult]) -> dict[str, int]:
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0, "Info": 0}
    for result in results:
        for severity, count in result.severity_counts.items():
            counts[severity] = counts.get(severity, 0) + count
    return counts


def _sum_scanner_statuses(results: list[BatchTargetResult]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for result in results:
        for scanner, status in result.scanner_statuses.items():
            key = f"{scanner}:{status}"
            counts[key] = counts.get(key, 0) + 1
    return dict(sorted(counts.items()))


def _render_batch_markdown(
    batch_result: BatchRunResult,
    innovation_metrics: dict[str, Any] | None = None,
) -> str:
    lines = [
        "# AgentAudit-LookSec 批量评测报告",
        "",
        f"- 目标总数：{batch_result.total_targets}",
        f"- 已扫描：{batch_result.scanned_targets}",
        f"- 已跳过：{batch_result.skipped_targets}",
        f"- 失败：{batch_result.failed_targets}",
        f"- 候选风险总数：{batch_result.total_findings}",
        f"- 严重等级分布：{_format_counts(batch_result.severity_counts) or '无'}",
        f"- LLM 调用：{batch_result.llm_budget.get('total_calls', 0)}",
        f"- LLM 费用（CNY）：{batch_result.llm_budget.get('total_cost_cny', 0.0)}",
        "",
        "## 扫描器状态",
        "",
        _format_counts(batch_result.scanner_status_counts) or "暂无扫描器状态。",
        "",
        "## 项目结果",
        "",
        "| 状态 | 项目 | 源码文件 | 风险 | High+ | 证据图 | 迭代 | 搜索 | 已验证 | 复核 | 验证 | LLM 调用 | 费用 | HTML 报告 | 说明 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for result in batch_result.target_results:
        report_link = f"`{result.html_report}`" if result.html_report else ""
        severity = result.severity_counts
        lines.append(
            f"| {result.status} | {result.name} | {result.source_files} | "
            f"{result.findings} | {severity.get('Critical', 0) + severity.get('High', 0)} | "
            f"{result.evidence_graphs} | {result.evidence_iterations} | {result.search_runs} | "
            f"{result.verified_or_confirmed} | {result.reviews} | {result.validations} | "
            f"{result.llm_calls} | {result.llm_cost_cny:.4f} | {report_link} | {result.message} |"
        )
    metrics = innovation_metrics or {}
    evidence = metrics.get("evidence_obligation_graph", {})
    cost = metrics.get("cost_aware_path", {})
    search = metrics.get("limited_depth_search", {})
    roles = metrics.get("multi_agent", {})
    lines.extend([
        "",
        "## 三项创新的真实运行统计",
        "",
        "### 证据义务图驱动验证",
        "",
        f"- 图数量：{evidence.get('graphs', 0)}",
        f"- 证据账本：{evidence.get('ledger_entries', 0)}",
        f"- 初始 / 最终平均覆盖率：{evidence.get('initial_coverage_average', 0)} / {evidence.get('final_coverage_average', 0)}",
        f"- 节点状态：{json.dumps(evidence.get('node_statuses', {}), ensure_ascii=False)}",
        "",
        "### 成本感知自适应路径",
        "",
        f"- 已执行验证动作：{cost.get('actions', 0)}",
        f"- 动作成本分布：{json.dumps(cost.get('estimated_costs', {}), ensure_ascii=False)}",
        f"- LLM 调用 / 费用：{cost.get('llm_calls', 0)} / ¥{float(cost.get('llm_cost_cny', 0)):.4f}",
        "",
        "### 有限深度 MCTS 搜索",
        "",
        f"- 搜索运行 / 收敛：{search.get('runs', 0)} / {search.get('converged', 0)}",
        f"- 最大路径深度 / 最大迭代：{search.get('max_depth', 0)} / {search.get('max_iterations', 0)}",
        f"- 多智能体角色调用：{json.dumps(roles.get('role_calls', {}), ensure_ascii=False)}",
        "",
    ])
    return "\n".join(lines)


def _render_batch_html(
    batch_result: BatchRunResult,
    innovation_metrics: dict[str, Any] | None = None,
) -> str:
    rows = "\n".join(
        f"<tr><td>{_html(result.status)}</td><td>{_html(result.name)}</td>"
        f"<td>{result.source_files}</td><td>{result.findings}</td>"
        f"<td>{result.severity_counts.get('Critical', 0) + result.severity_counts.get('High', 0)}</td>"
        f"<td>{result.evidence_graphs}</td><td>{result.evidence_iterations}</td><td>{result.search_runs}</td>"
        f"<td>{result.verified_or_confirmed}</td><td>{result.reviews}</td><td>{result.validations}</td>"
        f"<td>{result.llm_calls}</td><td>{result.llm_cost_cny:.4f}</td>"
        f"<td>{_report_link(result.html_report, batch_result.output_dir)}</td><td>{_html(result.message)}</td></tr>"
        for result in batch_result.target_results
    )
    status_items = "".join(
        f"<li><strong>{_html(name)}</strong>: {count}</li>"
        for name, count in batch_result.scanner_status_counts.items()
    )
    high_plus = batch_result.severity_counts.get("Critical", 0) + batch_result.severity_counts.get("High", 0)
    metrics = innovation_metrics or {}
    evidence = metrics.get("evidence_obligation_graph", {})
    cost = metrics.get("cost_aware_path", {})
    search = metrics.get("limited_depth_search", {})
    roles = metrics.get("multi_agent", {})
    innovation_cards = f"""
    <section class="panel">
      <h2>三项创新的真实运行统计</h2>
      <div class="metrics" style="grid-template-columns:repeat(3,minmax(0,1fr))">
        <div class="metric"><span>证据义务图驱动验证</span><strong>{evidence.get('graphs', 0)} 图</strong><small>账本 {evidence.get('ledger_entries', 0)}；覆盖率 {evidence.get('initial_coverage_average', 0)} → {evidence.get('final_coverage_average', 0)}</small></div>
        <div class="metric"><span>成本感知自适应路径</span><strong>{cost.get('actions', 0)} 动作</strong><small>LLM {cost.get('llm_calls', 0)} 次 / ¥{float(cost.get('llm_cost_cny', 0)):.4f}</small></div>
        <div class="metric"><span>有限深度 MCTS</span><strong>{search.get('runs', 0)} 搜索</strong><small>收敛 {search.get('converged', 0)}；最大深度 {search.get('max_depth', 0)}；角色 {_html(json.dumps(roles.get('role_calls', {}), ensure_ascii=False))}</small></div>
      </div>
    </section>
    """
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AgentAudit-LookSec 批量评测报告</title>
  <style>
    body {{ margin: 0; background: #f6f7f9; color: #1d252d; font: 14px/1.55 "Segoe UI", "Microsoft YaHei", Arial, sans-serif; }}
    header {{ background: #202a33; color: #fff; padding: 22px 28px; border-bottom: 4px solid #116a7b; }}
    main {{ max-width: 1280px; margin: 0 auto; padding: 22px; }}
    h1 {{ margin: 0; font-size: 24px; letter-spacing: 0; }}
    .metrics {{ display: grid; grid-template-columns: repeat(8, minmax(105px, 1fr)); gap: 12px; margin-bottom: 18px; }}
    .metric, .panel, table {{ background: #fff; border: 1px solid #d9e0e7; border-radius: 8px; box-shadow: 0 12px 30px rgba(29, 37, 45, 0.08); }}
    .metric {{ padding: 14px 16px; }}
    .metric span {{ display: block; color: #607080; font-size: 12px; }}
    .metric strong {{ font-size: 26px; }}
    .panel {{ padding: 14px 16px; margin-bottom: 18px; }}
    table {{ width: 100%; border-collapse: collapse; overflow: hidden; }}
    th, td {{ padding: 10px; border-bottom: 1px solid #d9e0e7; text-align: left; vertical-align: top; }}
    th {{ background: #f0f3f6; color: #607080; }}
    a {{ color: #116a7b; font-weight: 700; }}
    @media (max-width: 860px) {{ .metrics {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
  </style>
</head>
<body>
  <header><h1>AgentAudit-LookSec 批量评测报告</h1></header>
  <main>
    <section class="metrics">
      <div class="metric"><span>目标总数</span><strong>{batch_result.total_targets}</strong></div>
      <div class="metric"><span>已扫描</span><strong>{batch_result.scanned_targets}</strong></div>
      <div class="metric"><span>已跳过</span><strong>{batch_result.skipped_targets}</strong></div>
      <div class="metric"><span>失败</span><strong>{batch_result.failed_targets}</strong></div>
      <div class="metric"><span>候选风险</span><strong>{batch_result.total_findings}</strong></div>
      <div class="metric"><span>High+</span><strong>{high_plus}</strong></div>
      <div class="metric"><span>LLM 调用</span><strong>{batch_result.llm_budget.get('total_calls', 0)}</strong></div>
      <div class="metric"><span>LLM 费用</span><strong>¥{float(batch_result.llm_budget.get('total_cost_cny', 0.0)):.4f}</strong></div>
    </section>
    <section class="panel"><strong>报告口径：</strong>每个项目报告展示 Evidence Obligation Graph、成本感知动作序列、有限深度搜索、Multi-Agent 裁决、工具执行和 Docker/验证工件；未触发搜索会明确标记，不伪造执行记录。</section>
    <section class="panel">
      <h2>扫描器状态</h2>
      <ul>{status_items or "<li>暂无扫描器状态。</li>"}</ul>
    </section>
    {innovation_cards}
    <table>
      <thead>
        <tr><th>状态</th><th>项目</th><th>源码文件</th><th>风险</th><th>High+</th><th>证据图</th><th>成本感知迭代</th><th>有限深度搜索</th><th>已验证</th><th>复核</th><th>验证</th><th>LLM 调用</th><th>费用</th><th>报告</th><th>说明</th></tr>
      </thead>
      <tbody>{rows}</tbody>
    </table>
  </main>
</body>
</html>
"""


def _html(value: str) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _report_link(path: str, base_dir: str) -> str:
    if not path:
        return ""
    href = _relative_href(path, base_dir)
    escaped = _html(href)
    return f'<a href="{escaped}">打开报告</a>'


def _relative_href(path: str, base_dir: str) -> str:
    try:
        relative = Path(path).resolve().relative_to(Path(base_dir).resolve())
        return relative.as_posix()
    except (OSError, ValueError):
        return path.replace("\\", "/")


def _format_counts(counts: dict[str, int]) -> str:
    return ", ".join(f"{key}={value}" for key, value in counts.items() if value)
