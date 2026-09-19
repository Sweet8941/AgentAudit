"""Audit state machine with checkpoint/resume support."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


VALID_STATES = [
    "INIT",
    "RECON",
    "SCANNING",
    "REVIEWING",
    "VALIDATING",
    "EVIDENCE",
    "SEARCH",
    "REPORTING",
    "COMPLETED",
]

STATE_ORDER = {s: i for i, s in enumerate(VALID_STATES)}


@dataclass
class AuditState:
    stage: str = "INIT"
    target_path: str = ""
    finding_ids: list[str] = field(default_factory=list)
    completed_steps: list[str] = field(default_factory=list)
    checkpoint_data: dict[str, Any] = field(default_factory=dict)
    error: str = ""
    # Enriched checkpoint fields for resume without repeating paid work
    completed_finding_ids: list[str] = field(default_factory=list)
    tool_results_cache: dict[str, Any] = field(default_factory=dict)
    budget_spent_cny: float = 0.0
    llm_call_count: int = 0
    transition_log: list[dict[str, Any]] = field(default_factory=list)


class AuditStateMachine:
    def __init__(self, initial_state: AuditState | None = None) -> None:
        self.state = initial_state or AuditState()

    @property
    def stage(self) -> str:
        return self.state.stage

    @property
    def is_completed(self) -> bool:
        return self.state.stage == "COMPLETED"

    def can_transition_to(self, target: str) -> bool:
        if target not in STATE_ORDER:
            return False
        current_idx = STATE_ORDER.get(self.state.stage, -1)
        target_idx = STATE_ORDER[target]
        return target_idx >= current_idx

    def transition_to(self, target: str) -> None:
        if not self.can_transition_to(target):
            raise ValueError(
                f"Invalid transition: {self.state.stage} -> {target}. "
                f"Can only transition forward or stay."
            )
        if self.state.stage != target:
            self.state.completed_steps.append(self.state.stage)
        self.state.stage = target

    def record_findings(self, finding_ids: list[str]) -> None:
        self.state.finding_ids.extend(
            fid for fid in finding_ids if fid not in self.state.finding_ids
        )

    def log_transition(
        self,
        agent: str,
        finding_id: str = "",
        tool_calls: list[str] | None = None,
        output_summary: str = "",
        duration_seconds: float = 0.0,
        failure_reason: str = "",
    ) -> None:
        from datetime import datetime, timezone
        self.state.transition_log.append({
            "from_stage": self.state.stage,
            "agent": agent,
            "finding_id": finding_id,
            "tool_calls": tool_calls or [],
            "output_summary": output_summary[:500],
            "duration_seconds": round(duration_seconds, 3),
            "failure_reason": failure_reason[:200],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def set_checkpoint_data(self, key: str, value: Any) -> None:
        self.state.checkpoint_data[key] = value

    def get_checkpoint_data(self, key: str, default: Any = None) -> Any:
        return self.state.checkpoint_data.get(key, default)


class CheckpointStore:
    def __init__(self, checkpoint_dir: Path) -> None:
        self.checkpoint_dir = checkpoint_dir
        self.checkpoint_dir.mkdir(parents=True, exist_ok=True)

    def save(self, state: AuditState) -> Path:
        path = self.checkpoint_dir / "audit_state.json"
        data = asdict(state)
        data["saved_at"] = _now_iso()
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    def load(self) -> AuditState | None:
        path = self.checkpoint_dir / "audit_state.json"
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            data.pop("saved_at", None)
            return AuditState(**data)
        except (json.JSONDecodeError, TypeError):
            return None

    def exists(self) -> bool:
        return (self.checkpoint_dir / "audit_state.json").exists()


def _now_iso() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()
