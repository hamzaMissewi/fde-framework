from typing import Any, Callable

from fde.core.data_source import Record


TransformerFn = Callable[[Record], Record | None]


class Transformer:
    def __init__(self) -> None:
        self._steps: list[TransformerFn] = []

    def add_step(self, fn: TransformerFn) -> "Transformer":
        self._steps.append(fn)
        return self

    def transform(self, record: Record) -> Record | None:
        for step in self._steps:
            record = step(record)
            if record is None:
                return None
        return record

    def transform_all(self, records: list[Record]) -> list[Record]:
        result: list[Record] = []
        for r in records:
            transformed = self.transform(r)
            if transformed is not None:
                result.append(transformed)
        return result
