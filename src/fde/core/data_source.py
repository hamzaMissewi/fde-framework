from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from typing import Any


@dataclass
class Record:
    id: str
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)


class DataSource(ABC):
    @abstractmethod
    def extract(self) -> list[Record]:
        ...
