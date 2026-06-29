from abc import ABC, abstractmethod
from typing import Any


class VectorStore(ABC):
    @abstractmethod
    def ingest(self, texts: list[str], metadata: list[dict[str, Any]]) -> None:
        ...

    @abstractmethod
    def query(self, text: str, top_k: int = 2) -> list[str]:
        ...
