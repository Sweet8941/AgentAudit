from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agentaudit.campaign_models import CampaignState, now_iso


_PLAIN_EVENT = re.compile(
    r"^(?P<timestamp>\S+)\s+(?P<source>[^:\s]+):(?P<event>\S+)\s*(?P<detail>.*)$"
)
_REWARD = re.compile(r"\breward=(?P<value>-?\d+(?:\.\d+)?)")
_COVERAGE = re.compile(r"\bcoverage=(?P<value>\d+(?:\.\d+)?)")


class CampaignStore:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def campaign_dir(self, campaign_id: str) -> Path:
        return self.root / campaign_id

    def create(self, campaign: CampaignState) -> None:
        directory = self.campaign_dir(campaign.campaign_id)
        if (directory / "state.json").exists():
            raise ValueError(f"Campaign already exists: {campaign.campaign_id}")
        directory.mkdir(parents=True, exist_ok=True)
        self.save(campaign)
        _atomic_write_json(
            directory / "budget-limits.json",
            {
                "soft_limit_cny": campaign.budget_soft_cny,
                "hard_limit_cny": campaign.budget_hard_cny,
            },
        )

    def load(self, campaign_id: str) -> CampaignState | None:
        path = self.campaign_dir(campaign_id) / "state.json"
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None
        if not isinstance(data, dict):
            return None
        try:
            return CampaignState.from_dict(data)
        except (TypeError, ValueError):
            return None

    def save(self, campaign: CampaignState) -> None:
        campaign.updated_at = now_iso()
        _atomic_write_json(
            self.campaign_dir(campaign.campaign_id) / "state.json",
            campaign.to_dict(),
        )

    def list(self) -> list[CampaignState]:
        campaigns = [
            state
            for directory in self.root.iterdir()
            if directory.is_dir()
            for state in [self.load(directory.name)]
            if state is not None
        ]
        return sorted(campaigns, key=lambda item: item.created_at, reverse=True)

    def append_event(self, campaign_id: str, event: dict[str, Any]) -> None:
        payload = dict(event)
        payload.setdefault("timestamp", now_iso())
        payload.setdefault("campaign_id", campaign_id)
        payload.setdefault("target", "")
        payload.setdefault("source", "system")
        payload.setdefault("event", "message")
        payload.setdefault("stage", "SYSTEM")
        payload.setdefault("detail", "")
        payload.setdefault("metrics", {})
        path = self.campaign_dir(campaign_id) / "campaign-events.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, ensure_ascii=False) + "\n")

    def read_events(
        self,
        campaign_id: str,
        offset: int = 0,
        limit: int | None = None,
    ) -> tuple[list[dict[str, Any]], int]:
        path = self.campaign_dir(campaign_id) / "campaign-events.jsonl"
        if not path.exists():
            return [], max(0, offset)
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            return [], max(0, offset)
        start = max(0, offset)
        selected = lines[start:] if limit is None else lines[start : start + max(0, limit)]
        events: list[dict[str, Any]] = []
        for line in selected:
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(item, dict):
                events.append(item)
        return events, start + len(selected)


def parse_progress_line(
    line: str,
    campaign_id: str,
    target: str,
) -> dict[str, Any]:
    text = line.strip()
    try:
        structured = json.loads(text)
    except json.JSONDecodeError:
        structured = None
    if isinstance(structured, dict):
        event = dict(structured)
        event.setdefault("timestamp", now_iso())
        event["campaign_id"] = campaign_id
        event["target"] = target
        event.setdefault("source", "system")
        event.setdefault("event", "message")
        event.setdefault("stage", _stage_for_source(str(event["source"])))
        event.setdefault("detail", "")
        event.setdefault("metrics", {})
        return event

    match = _PLAIN_EVENT.match(text)
    if match:
        timestamp = match.group("timestamp")
        source = match.group("source")
        event_name = match.group("event")
        detail = match.group("detail")
    else:
        timestamp = datetime.now(timezone.utc).isoformat()
        source = "system"
        event_name = "message"
        detail = text
    metrics: dict[str, Any] = {}
    reward = _REWARD.search(detail)
    coverage = _COVERAGE.search(detail)
    if reward:
        metrics["reward"] = float(reward.group("value"))
    if coverage:
        metrics["coverage"] = float(coverage.group("value"))
    if source == "mcts":
        metrics["converged"] = "not converged" not in detail.lower()
    return {
        "timestamp": timestamp,
        "campaign_id": campaign_id,
        "target": target,
        "source": source,
        "event": event_name,
        "stage": _stage_for_source(source),
        "detail": detail,
        "metrics": metrics,
    }


def _stage_for_source(source: str) -> str:
    lowered = source.lower()
    if "scanner" in lowered or lowered in {"recon-agent", "filter-agent"}:
        return "SCANNING" if "scanner" in lowered else "RECON"
    if lowered in {"mcts", "beam-search"}:
        return "SEARCH"
    if "evidence" in lowered:
        return "EVIDENCE"
    if "report" in lowered:
        return "REPORTING"
    if "llm" in lowered or lowered in {"auditor", "critic", "judge"}:
        return "REVIEWING"
    return "SYSTEM"


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    temporary.replace(path)
