from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


CAMPAIGN_FINAL_STATUSES = {
    "budget_stopped",
    "completed",
    "completed_with_failures",
    "failed",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def slugify_target(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip().lower()).strip("-")
    return slug or "target"


@dataclass
class CampaignTargetState:
    slug: str
    name: str
    status: str = "pending"
    message: str = ""
    report_dir: str = ""
    reports: dict[str, str] = field(default_factory=dict)
    started_at: str = ""
    completed_at: str = ""
    summary: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CampaignTargetState":
        allowed = cls.__dataclass_fields__
        return cls(**{key: value for key, value in data.items() if key in allowed})


@dataclass
class CampaignState:
    campaign_id: str
    name: str
    status: str
    created_at: str
    updated_at: str
    manifest_path: str
    mode: str
    llm_strategy: str
    llm_profile: str
    llm_rounds: int
    llm_top_n: int
    budget_soft_cny: float
    budget_hard_cny: float
    budget_spent_cny: float
    current_target: str
    completed_targets: int
    failed_targets: int
    pause_requested: bool
    worker_pid: int | None
    message: str
    reports: dict[str, str]
    targets: list[CampaignTargetState]
    use_llm: bool = True
    confirm_paid_run: bool = False

    @classmethod
    def new_deep5(
        cls,
        campaign_id: str,
        manifest_path: str,
        target_names: list[str],
        name: str = "Deep-5 正式十目标深度审计",
    ) -> "CampaignState":
        now = now_iso()
        return cls(
            campaign_id=campaign_id,
            name=name,
            status="queued",
            created_at=now,
            updated_at=now,
            manifest_path=manifest_path,
            mode="research",
            llm_strategy="unified",
            llm_profile="deepseek",
            llm_rounds=3,
            llm_top_n=5,
            budget_soft_cny=40.0,
            budget_hard_cny=50.0,
            budget_spent_cny=0.0,
            current_target="",
            completed_targets=0,
            failed_targets=0,
            pause_requested=False,
            worker_pid=None,
            message="",
            reports={},
            targets=[
                CampaignTargetState(slug=slugify_target(target), name=target)
                for target in target_names
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CampaignState":
        payload = dict(data)
        payload["targets"] = [
            CampaignTargetState.from_dict(item)
            for item in payload.get("targets", [])
            if isinstance(item, dict)
        ]
        allowed = cls.__dataclass_fields__
        return cls(**{key: value for key, value in payload.items() if key in allowed})

    @property
    def is_final(self) -> bool:
        return self.status in CAMPAIGN_FINAL_STATUSES
