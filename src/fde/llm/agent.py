from abc import ABC, abstractmethod


class Agent(ABC):
    @abstractmethod
    def ask(self, question: str, context: str | None = None) -> str:
        ...
