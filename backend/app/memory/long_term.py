from __future__ import annotations

import math
from collections import Counter
from uuid import uuid4

try:
    from qdrant_client import QdrantClient
    from qdrant_client.http import models as rest
except ImportError:  # pragma: no cover
    QdrantClient = None
    rest = None


class LongTermMemory:
    """Qdrant-backed semantic memory with deterministic local embeddings."""

    def __init__(self, url: str, collection_name: str):
        self._client = QdrantClient(url=url) if QdrantClient else None
        self._collection_name = collection_name
        self._in_memory: list[dict] = []
        self._ensure_collection()

    def _ensure_collection(self) -> None:
        if self._client is None:
            return
        try:
            self._client.create_collection(
                collection_name=self._collection_name,
                vectors_config=rest.VectorParams(size=64, distance=rest.Distance.COSINE),
            )
        except Exception:
            pass

    def _embed(self, text: str) -> list[float]:
        counts = Counter(token.lower() for token in text.split())
        vector = [0.0] * 64
        for token, count in counts.items():
            vector[hash(token) % 64] += float(count)
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        return [value / norm for value in vector]

    async def add_document(self, text: str, metadata: dict | None = None, doc_id: str | None = None) -> str:
        memory_id = doc_id or str(uuid4())
        payload = {"text": text, **(metadata or {})}
        vector = self._embed(text)
        try:
            self._client.upsert(
                collection_name=self._collection_name,
                points=[rest.PointStruct(id=memory_id, vector=vector, payload=payload)],
            )
        except Exception:
            self._in_memory.append({"id": memory_id, "text": text, "metadata": metadata or {}, "vector": vector})
        return memory_id

    async def search(self, query: str, limit: int = 5) -> list[dict]:
        vector = self._embed(query)
        try:
            results = self._client.search(collection_name=self._collection_name, query_vector=vector, limit=limit)
            return [{"id": str(result.id), "score": result.score, **(result.payload or {})} for result in results]
        except Exception:
            scored = []
            for item in self._in_memory:
                score = sum(left * right for left, right in zip(vector, item["vector"], strict=False))
                scored.append({"id": item["id"], "score": score, "text": item["text"], **item["metadata"]})
            return sorted(scored, key=lambda row: row["score"], reverse=True)[:limit]
