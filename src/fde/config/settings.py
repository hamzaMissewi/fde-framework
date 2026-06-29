import json
import os
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Settings:
    openai_api_key: str = ""
    model: str = "gpt-4o"
    temperature: float = 0.2
    embedding_model: str = "text-embedding-3-small"
    extra: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            model=os.getenv("FDE_MODEL", "gpt-4o"),
            temperature=float(os.getenv("FDE_TEMPERATURE", "0.2")),
            embedding_model=os.getenv("FDE_EMBEDDING_MODEL", "text-embedding-3-small"),
        )

    @classmethod
    def from_file(cls, path: str) -> "Settings":
        with open(path) as f:
            data = json.load(f)
        return cls(
            openai_api_key=data.get("openai_api_key", ""),
            model=data.get("model", "gpt-4o"),
            temperature=data.get("temperature", 0.2),
            embedding_model=data.get("embedding_model", "text-embedding-3-small"),
            extra=data.get("extra", {}),
        )

    def apply(self) -> None:
        if self.openai_api_key:
            os.environ["OPENAI_API_KEY"] = self.openai_api_key
