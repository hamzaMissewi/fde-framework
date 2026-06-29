import numpy as np
from fde.vectordb.in_memory import InMemoryVectorStore


def simple_embedding(text: str) -> list[float]:
    vec = np.zeros(10)
    for i, ch in enumerate(text[:10]):
        vec[i] = ord(ch) / 255.0
    return vec.tolist()


def test_ingest_and_query():
    store = InMemoryVectorStore(embedding_fn=simple_embedding)
    store.ingest(
        texts=["apple banana fruit", "dog cat animal", "car truck vehicle"],
        metadata=[{}, {}, {}],
    )
    results = store.query("fruit", top_k=1)
    assert len(results) == 1
    assert "fruit" in results[0]


def test_top_k():
    store = InMemoryVectorStore(embedding_fn=simple_embedding)
    store.ingest(
        texts=["apple banana", "dog cat", "car truck", "house roof"],
        metadata=[{}, {}, {}, {}],
    )
    results = store.query("apple", top_k=3)
    assert len(results) == 3
