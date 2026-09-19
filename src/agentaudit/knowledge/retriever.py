from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from agentaudit.knowledge.chunker import KnowledgeChunk


@dataclass(frozen=True)
class RetrievedChunk:
    chunk: KnowledgeChunk
    score: float


class KnowledgeRetriever(Protocol):
    def query(
        self,
        text: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]: ...


class NullRetriever:
    def query(
        self,
        text: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        return []
