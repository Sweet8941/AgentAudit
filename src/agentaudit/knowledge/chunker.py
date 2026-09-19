from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

from agentaudit.knowledge.parsers import KnowledgeDoc


@dataclass(frozen=True)
class KnowledgeChunk:
    chunk_id: str
    doc_id: str
    text: str
    metadata: dict[str, Any]


def chunk_documents(
    docs: Iterable[KnowledgeDoc],
    max_chars: int = 800,
    overlap: int = 100,
) -> list[KnowledgeChunk]:
    chunks: list[KnowledgeChunk] = []
    for doc in docs:
        if not doc.text.strip():
            continue
        doc_chunks = _chunk_text(doc.text, max_chars, overlap)
        for idx, text in enumerate(doc_chunks):
            chunks.append(KnowledgeChunk(
                chunk_id=f"{doc.doc_id}#{idx}",
                doc_id=doc.doc_id,
                text=text,
                metadata=dict(doc.metadata),
            ))
    return chunks


def _chunk_text(text: str, max_chars: int, overlap: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]

    sentences = _split_sentences(text)
    chunks: list[str] = []
    current: list[str] = []
    current_len = 0

    for sentence in sentences:
        sent_len = len(sentence)
        if current_len + sent_len > max_chars and current:
            chunks.append(" ".join(current))
            overlap_text = " ".join(current)
            overlap_start = max(0, len(overlap_text) - overlap)
            overlap_sentences = _split_sentences(overlap_text[overlap_start:])
            current = overlap_sentences
            current_len = sum(len(s) for s in current)

        current.append(sentence)
        current_len += sent_len

    if current:
        chunks.append(" ".join(current))

    return chunks


def _split_sentences(text: str) -> list[str]:
    parts = re_split_sentences(text)
    return [p.strip() for p in parts if p.strip()]


def re_split_sentences(text: str) -> list[str]:
    import re
    return re.split(r'(?<=[.!?])\s+', text)
