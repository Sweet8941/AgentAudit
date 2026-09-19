from __future__ import annotations

import os
from pathlib import Path

from agentaudit.batch import BatchTarget, BatchTargetResult, load_targets, run_batch
from agentaudit.budget import LLMBudgetLedger
from agentaudit.campaign_models import CampaignState, now_iso, slugify_target
from agentaudit.campaign_store import CampaignStore
from agentaudit.config import load_llm_config


FORMAL_SCANNERS = [
    "rules",
    "semgrep",
    "gitleaks",
    "bandit",
    "osv",
    "pip-audit",
    "npm-audit",
    "gosec",
    "codeql",
    "joern",
]


def run_campaign_worker(campaign_dir: Path, project_root: Path) -> int:
    campaign_dir = campaign_dir.resolve()
    project_root = project_root.resolve()
    store = CampaignStore(campaign_dir.parent)
    state = store.load(campaign_dir.name)
    if state is None:
        return 2
    preflight_complete = False
    try:
        _force_unified_deepseek()
        state.status = "preflight"
        state.message = "Campaign preflight started."
        store.save(state)
        store.append_event(
            state.campaign_id,
            {
                "source": "campaign-worker",
                "event": "preflight_started",
                "stage": "PREFLIGHT",
                "detail": state.message,
            },
        )
        _preflight_campaign(state, project_root)
        preflight_complete = True
        state = store.load(state.campaign_id) or state
        state.status = "running"
        state.message = "Campaign scan started."
        state.worker_pid = os.getpid()
        store.save(state)
        store.append_event(
            state.campaign_id,
            {
                "source": "campaign-worker",
                "event": "started",
                "stage": "SYSTEM",
                "detail": state.message,
                "metrics": {"worker_pid": state.worker_pid},
            },
        )

        completed_slugs = {
            target.slug for target in state.targets if target.status == "completed"
        }

        def on_target_start(target: BatchTarget) -> None:
            current = store.load(state.campaign_id)
            if current is None:
                return
            slug = slugify_target(target.name)
            current.current_target = slug
            child = _find_target(current, slug)
            if child is not None:
                child.status = "running"
                child.started_at = child.started_at or now_iso()
                child.message = "Target scan started."
            store.save(current)
            store.append_event(
                current.campaign_id,
                {
                    "target": slug,
                    "source": "campaign-worker",
                    "event": "target_started",
                    "stage": "RECON",
                    "detail": f"Starting target {target.name}.",
                },
            )

        def on_target_result(result: BatchTargetResult) -> None:
            current = store.load(state.campaign_id)
            if current is None:
                return
            slug = slugify_target(result.name)
            child = _find_target(current, slug)
            if child is not None:
                child.status = "completed" if result.status == "scanned" else "failed"
                child.message = result.message
                child.report_dir = result.report_dir
                child.completed_at = now_iso()
                child.reports = {
                    key: value
                    for key, value in {
                        "json": result.json_report,
                        "markdown": result.markdown_report,
                        "html": result.html_report,
                    }.items()
                    if value
                }
                child.summary = {
                    "findings": result.findings,
                    "evidence_graphs": result.evidence_graphs,
                    "evidence_iterations": result.evidence_iterations,
                    "search_runs": result.search_runs,
                    "verified_or_confirmed": result.verified_or_confirmed,
                    "llm_calls": result.llm_calls,
                    "llm_cost_cny": result.llm_cost_cny,
                }
            _refresh_counts(current)
            _refresh_budget(current, campaign_dir)
            store.save(current)
            store.append_event(
                current.campaign_id,
                {
                    "target": slug,
                    "source": "campaign-worker",
                    "event": "target_completed" if result.status == "scanned" else "target_failed",
                    "stage": "REPORTING",
                    "detail": result.message,
                    "metrics": child.summary if child is not None else {},
                },
            )

        def should_pause() -> bool:
            current = store.load(state.campaign_id)
            return bool(current and current.pause_requested)

        result = run_batch(
            manifest_path=Path(state.manifest_path),
            output_dir=campaign_dir,
            scanner_names=FORMAL_SCANNERS,
            review=True,
            validate=True,
            runtime_execute=True,
            use_llm=state.use_llm,
            llm_profile=state.llm_profile,
            llm_rounds=state.llm_rounds,
            llm_top_n=state.llm_top_n,
            budget_soft=state.budget_soft_cny,
            budget_hard=state.budget_hard_cny,
            budget_ledger_path=campaign_dir / "llm-campaign-usage.jsonl",
            budget_limits_path=campaign_dir / "budget-limits.json",
            mode=state.mode,
            budget_iterations=5,
            budget_total=30,
            search_mode="mcts",
            completed_target_slugs=completed_slugs,
            should_pause=should_pause,
            on_target_start=on_target_start,
            on_target_result=on_target_result,
        )
        final_state = store.load(state.campaign_id) or state
        _refresh_counts(final_state)
        _refresh_budget(final_state, campaign_dir)
        final_state.budget_spent_cny = max(
            final_state.budget_spent_cny,
            float(result.llm_budget.get("total_cost_cny", 0.0)),
        )
        final_state.worker_pid = None
        final_state.current_target = ""
        final_state.reports = {
            key: str(campaign_dir / filename)
            for key, filename in {
                "json": "batch-report.json",
                "markdown": "batch-report.md",
                "html": "batch-report.html",
            }.items()
            if (campaign_dir / filename).exists()
        }
        if final_state.pause_requested:
            final_state.status = "paused"
            final_state.message = "Campaign paused after the current target."
        elif final_state.failed_targets:
            final_state.status = "completed_with_failures"
            final_state.message = (
                f"Campaign completed with {final_state.failed_targets} failed target(s)."
            )
        else:
            final_state.status = "completed"
            final_state.message = (
                f"Campaign completed: {final_state.completed_targets} target(s) scanned."
            )
        store.save(final_state)
        store.append_event(
            final_state.campaign_id,
            {
                "source": "campaign-worker",
                "event": final_state.status,
                "stage": "COMPLETED",
                "detail": final_state.message,
                "metrics": {
                    "completed_targets": final_state.completed_targets,
                    "failed_targets": final_state.failed_targets,
                    "budget_spent_cny": final_state.budget_spent_cny,
                },
            },
        )
        return 0
    except Exception as exc:
        failed = store.load(state.campaign_id) or state
        failed.worker_pid = None
        failed.status = "interrupted" if preflight_complete else "failed"
        failed.message = str(exc)
        store.save(failed)
        store.append_event(
            failed.campaign_id,
            {
                "source": "campaign-worker",
                "event": failed.status,
                "stage": "FAILED",
                "detail": str(exc),
            },
        )
        return 1


def _force_unified_deepseek() -> None:
    os.environ["AGENTAUDIT_LLM_PROFILE"] = "deepseek"
    deepseek = load_llm_config(enabled=True, profile="deepseek")
    role_max_tokens = max(2400, deepseek.max_tokens)
    for role in ("AUDITOR", "CRITIC", "JUDGE"):
        prefix = f"AGENTAUDIT_LLM_{role}_"
        os.environ[prefix + "PROFILE"] = "deepseek"
        os.environ[prefix + "PROVIDER"] = deepseek.provider
        os.environ[prefix + "BASE_URL"] = deepseek.base_url
        os.environ[prefix + "API_KEY"] = deepseek.api_key
        os.environ[prefix + "MODEL"] = deepseek.model
        os.environ[prefix + "TIMEOUT_SECONDS"] = str(deepseek.timeout_seconds)
        os.environ[prefix + "MAX_TOKENS"] = str(role_max_tokens)
        os.environ[prefix + "TEMPERATURE"] = str(deepseek.temperature)
        os.environ[prefix + "ENABLE_THINKING"] = (
            "true" if deepseek.enable_thinking else "false"
        )
        if deepseek.thinking_budget is None:
            os.environ.pop(prefix + "THINKING_BUDGET", None)
        else:
            os.environ[prefix + "THINKING_BUDGET"] = str(deepseek.thinking_budget)


def _preflight_campaign(state: CampaignState, project_root: Path) -> None:
    manifest = Path(state.manifest_path)
    if not manifest.exists():
        raise FileNotFoundError(f"Campaign manifest does not exist: {manifest}")
    targets = load_targets(manifest)
    if len(targets) != len(state.targets):
        raise ValueError(
            f"Campaign state has {len(state.targets)} targets but manifest has {len(targets)}."
        )
    for target in targets:
        if not target.local_path:
            continue
        path = Path(target.local_path)
        if not path.is_absolute():
            path = (manifest.parent / path).resolve()
        if not path.exists() or not path.is_dir():
            raise FileNotFoundError(f"Campaign target does not exist: {path}")
    if state.use_llm:
        config = load_llm_config(enabled=True, profile=state.llm_profile)
        if not config.is_ready:
            raise ValueError("DeepSeek LLM profile is not configured.")


def _find_target(state: CampaignState, slug: str):
    return next((item for item in state.targets if item.slug == slug), None)


def _refresh_counts(state: CampaignState) -> None:
    state.completed_targets = sum(item.status == "completed" for item in state.targets)
    state.failed_targets = sum(item.status == "failed" for item in state.targets)


def _refresh_budget(state: CampaignState, campaign_dir: Path) -> None:
    ledger = LLMBudgetLedger(
        state.budget_soft_cny,
        state.budget_hard_cny,
        campaign_dir / "llm-campaign-usage.jsonl",
        limits_path=campaign_dir / "budget-limits.json",
    )
    state.budget_soft_cny = ledger.soft_limit_cny
    state.budget_hard_cny = ledger.hard_limit_cny
    state.budget_spent_cny = ledger.total_cost_cny
