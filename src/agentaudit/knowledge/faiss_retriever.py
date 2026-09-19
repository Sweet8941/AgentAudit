from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from agentaudit.knowledge.chunker import KnowledgeChunk
from agentaudit.knowledge.retriever import RetrievedChunk

try:
    import faiss
    from fastembed import TextEmbedding
    _AVAILABLE = True
except ImportError:
    _AVAILABLE = False


def is_available() -> bool:
    return _AVAILABLE


class FaissRetriever:
    def __init__(self, index_path: Path, model_name: str = "BAAI/bge-small-en-v1.5") -> None:
        self.index_path = index_path
        self.model_name = model_name
        self._index = None
        self._chunks: list[KnowledgeChunk] = []
        self._embedder = None

        meta_path = index_path / "meta.json"
        chunks_path = index_path / "chunks.jsonl"
        vectors_path = index_path / "vectors.faiss"

        if meta_path.exists() and chunks_path.exists() and vectors_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            self.model_name = meta.get("model_name", model_name)

            self._chunks = []
            for line in chunks_path.read_text(encoding="utf-8").strip().split("\n"):
                if line.strip():
                    entry = json.loads(line)
                    self._chunks.append(KnowledgeChunk(
                        chunk_id=entry["chunk_id"],
                        doc_id=entry["doc_id"],
                        text=entry["text"],
                        metadata=entry.get("metadata", {}),
                    ))

            self._index = faiss.read_index(str(vectors_path))

    @classmethod
    def build(
        cls,
        chunks: list[KnowledgeChunk],
        out_dir: Path,
        model_name: str = "BAAI/bge-small-en-v1.5",
    ) -> FaissRetriever:
        if not _AVAILABLE:
            raise RuntimeError("faiss-cpu and fastembed must be installed to build index")

        out_dir.mkdir(parents=True, exist_ok=True)

        if not chunks:
            raise RuntimeError("No chunks to index — ensure knowledge data is loaded")

        embedder = TextEmbedding(model_name=model_name)
        texts = [chunk.text for chunk in chunks]
        vectors = list(embedder.embed(texts))

        import numpy as np
        arr = np.array(vectors, dtype=np.float32)
        faiss.normalize_L2(arr)

        index = faiss.IndexFlatIP(arr.shape[1])
        index.add(arr)
        faiss.write_index(index, str(out_dir / "vectors.faiss"))

        chunks_jsonl = out_dir / "chunks.jsonl"
        with open(chunks_jsonl, "w", encoding="utf-8") as f:
            for chunk in chunks:
                f.write(json.dumps({
                    "chunk_id": chunk.chunk_id,
                    "doc_id": chunk.doc_id,
                    "text": chunk.text,
                    "metadata": chunk.metadata,
                }, ensure_ascii=False) + "\n")

        meta = {
            "model_name": model_name,
            "dim": arr.shape[1],
            "chunk_count": len(chunks),
        }
        (out_dir / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

        return cls(out_dir, model_name=model_name)

    def query(
        self,
        text: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
    ) -> list[RetrievedChunk]:
        if self._index is None or not self._chunks:
            return []

        if self._embedder is None:
            self._embedder = TextEmbedding(model_name=self.model_name)

        import numpy as np
        query_vec = np.array(list(self._embedder.embed([text])), dtype=np.float32)
        faiss.normalize_L2(query_vec)

        fetch_k = top_k * 3 if filters else top_k
        scores, indices = self._index.search(query_vec, min(fetch_k, len(self._chunks)))

        results: list[RetrievedChunk] = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0 or idx >= len(self._chunks):
                continue
            chunk = self._chunks[idx]
            if filters and not _matches_filters(chunk, filters):
                continue
            results.append(RetrievedChunk(chunk=chunk, score=float(score)))
            if len(results) >= top_k:
                break

        return results


def _matches_filters(chunk: KnowledgeChunk, filters: dict[str, Any]) -> bool:
    for key, value in filters.items():
        chunk_val = chunk.metadata.get(key)
        if chunk_val != value:
            if isinstance(value, list) and chunk_val in value:
                continue
            return False
    return True
