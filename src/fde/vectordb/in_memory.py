from typing import Any
import numpy as np

from fde.vectordb.base import VectorStore


class InMemoryVectorStore(VectorStore):
    def __init__(self, embedding_fn):
        self._embedding_fn = embedding_fn
        self._texts: list[str] = []
        self._embeddings: list[np.ndarray] = []

    def ingest(self, texts: list[str], metadata: list[dict[str, Any]] | None = None) -> None:
        for text in texts:
            emb = np.array(self._embedding_fn(text))
            self._texts.append(text)
            self._embeddings.append(emb)

    def query(self, text: str, top_k: int = 2) -> list[str]:
        query_emb = np.array(self._embedding_fn(text))
        scores: list[tuple[float, int]] = []
        for i, stored_emb in enumerate(self._embeddings):
            dot = float(np.dot(query_emb, stored_emb))
            norm_q = float(np.linalg.norm(query_emb))
            norm_s = float(np.linalg.norm(stored_emb))
            similarity = dot / (norm_q * norm_s) if norm_q and norm_s else 0.0
            scores.append((similarity, i))
        scores.sort(key=lambda x: x[0], reverse=True)
        return [self._texts[i] for _, i in scores[:top_k]]
