from __future__ import annotations

import ctypes
import json
import os
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from agentaudit.batch import load_targets
from agentaudit.budget import LLMBudgetLedger
from agentaudit.campaign_models import CampaignState
from agentaudit.campaign_store import CampaignStore


PopenFactory = Callable[..., Any]


class CampaignManager:
    def __init__(
        self,
        campaigns_root: Path,
        project_root: Path,
        popen_factory: PopenFactory = subprocess.Popen,
    ) -> None:
        self.store = CampaignStore(campaigns_root)
        self.project_root = project_root.resolve()
        self.popen_factory = popen_factory

    def create_deep5(
        self,
        manifest_path: Path,
        *,
        name: str = "Deep-5 正式十目标深度审计",
        use_llm: bool = True,
        confirm_paid_run: bool = False,
        budget_soft_cny: float = 40.0,
        budget_hard_cny: float = 50.0,
    ) -> CampaignState:
        manifest = manifest_path.resolve()
        targets = load_targets(manifest)
        if len(targets) != 10:
            raise ValueError(f"Deep-5 campaign requires 10 targets, got {len(targets)}.")
        campaign_id = (
            f"deep5-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-"
            f"{uuid.uuid4().hex[:6]}"
        )
        state = CampaignState.new_deep5(
            campaign_id=campaign_id,
            manifest_path=str(manifest),
            target_names=[target.name for target in targets],
            name=name,
        )
        if budget_soft_cny > budget_hard_cny:
            raise ValueError("Soft limit cannot exceed hard limit.")
        state.use_llm = use_llm
        state.confirm_paid_run = confirm_paid_run
        state.budget_soft_cny = float(budget_soft_cny)
        state.budget_hard_cny = float(budget_hard_cny)
        self.store.create(state)
        LLMBudgetLedger(
            state.budget_soft_cny,
            state.budget_hard_cny,
            self.store.campaign_dir(state.campaign_id) / "llm-campaign-usage.jsonl",
            limits_path=self.store.campaign_dir(state.campaign_id) / "budget-limits.json",
        ).update_limits(state.budget_soft_cny, state.budget_hard_cny)
        return state

    def start(self, campaign_id: str) -> CampaignState:
        state = self._required(campaign_id)
        if state.worker_pid and _pid_is_running(state.worker_pid):
            raise ValueError("Campaign worker is already running.")
        campaign_dir = self.store.campaign_dir(campaign_id)
        stdout_path = campaign_dir / "worker-stdout.log"
        stderr_path = campaign_dir / "worker-stderr.log"
        command = [
            sys.executable,
            "-m",
            "agentaudit",
            "campaign-worker",
            "--campaign-dir",
            str(campaign_dir),
            "--project-root",
            str(self.project_root),
        ]
        environment = os.environ.copy()
        source_path = str(self.project_root / "src")
        existing_pythonpath = environment.get("PYTHONPATH", "")
        environment["PYTHONPATH"] = (
            source_path
            if not existing_pythonpath
            else source_path + os.pathsep + existing_pythonpath
        )
        kwargs: dict[str, Any] = {
            "cwd": str(self.project_root),
            "stdin": subprocess.DEVNULL,
            "env": environment,
        }
        if os.name == "nt":
            kwargs["creationflags"] = (
                subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS
            )
        else:
            kwargs["start_new_session"] = True
        stdout_handle = stdout_path.open("ab")
        stderr_handle = stderr_path.open("ab")
        kwargs["stdout"] = stdout_handle
        kwargs["stderr"] = stderr_handle
        try:
            process = self.popen_factory(command, **kwargs)
        finally:
            stdout_handle.close()
            stderr_handle.close()
        state.worker_pid = int(process.pid)
        state.message = "Campaign worker launched."
        self.store.save(state)
        self.store.append_event(
            campaign_id,
            {
                "source": "campaign-manager",
                "event": "worker_started",
                "stage": "SYSTEM",
                "detail": f"Worker PID {state.worker_pid} launched.",
                "metrics": {"worker_pid": state.worker_pid},
            },
        )
        return state

    def request_pause(self, campaign_id: str) -> CampaignState:
        state = self._required(campaign_id)
        if state.is_final:
            raise ValueError("Final campaigns cannot be paused.")
        state.pause_requested = True
        state.status = "pause_requested"
        state.message = "Pause requested; the worker will stop after the current target."
        self.store.save(state)
        return state

    def resume(self, campaign_id: str) -> CampaignState:
        state = self._required(campaign_id)
        if state.status not in {"paused", "interrupted", "budget_stopped"}:
            raise ValueError(f"Campaign cannot resume from status {state.status}.")
        state.pause_requested = False
        state.worker_pid = None
        state.status = "queued"
        state.message = "Campaign queued for resume."
        self.store.save(state)
        return self.start(campaign_id)

    def increase_budget(
        self,
        campaign_id: str,
        soft_limit_cny: float,
        hard_limit_cny: float,
    ) -> CampaignState:
        state = self._required(campaign_id)
        campaign_dir = self.store.campaign_dir(campaign_id)
        ledger = LLMBudgetLedger(
            state.budget_soft_cny,
            state.budget_hard_cny,
            campaign_dir / "llm-campaign-usage.jsonl",
            limits_path=campaign_dir / "budget-limits.json",
        )
        ledger.update_limits(soft_limit_cny, hard_limit_cny)
        state.budget_soft_cny = ledger.soft_limit_cny
        state.budget_hard_cny = ledger.hard_limit_cny
        state.budget_spent_cny = ledger.total_cost_cny
        self.store.save(state)
        self.store.append_event(
            campaign_id,
            {
                "source": "campaign-manager",
                "event": "budget_increased",
                "stage": "BUDGET",
                "detail": (
                    f"Budget increased to soft={state.budget_soft_cny}, "
                    f"hard={state.budget_hard_cny} CNY."
                ),
                "metrics": ledger.summary(),
            },
        )
        return state

    def reconcile(self) -> None:
        for state in self.store.list():
            if state.status not in {
                "queued",
                "preflight",
                "running",
                "pause_requested",
            }:
                continue
            if not state.worker_pid:
                if state.status != "queued":
                    state.status = "interrupted"
                    state.message = "Campaign worker PID is missing."
                    self.store.save(state)
                continue
            if not _pid_is_running(state.worker_pid):
                state.status = "interrupted"
                state.message = f"Campaign worker PID {state.worker_pid} is not running."
                state.worker_pid = None
                self.store.save(state)

    def _required(self, campaign_id: str) -> CampaignState:
        state = self.store.load(campaign_id)
        if state is None:
            raise KeyError(campaign_id)
        return state


def _pid_is_running(pid: int) -> bool:
    if pid <= 0:
        return False
    if os.name != "nt":
        try:
            os.kill(pid, 0)
        except OSError:
            return False
        return True
    process_query_limited_information = 0x1000
    still_active = 259
    handle = ctypes.windll.kernel32.OpenProcess(
        process_query_limited_information,
        False,
        pid,
    )
    if not handle:
        return False
    try:
        exit_code = ctypes.c_ulong()
        if not ctypes.windll.kernel32.GetExitCodeProcess(
            handle,
            ctypes.byref(exit_code),
        ):
            return False
        return exit_code.value == still_active
    finally:
        ctypes.windll.kernel32.CloseHandle(handle)
