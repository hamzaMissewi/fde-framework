from fde.core.data_source import DataSource, Record


class LegacyConnector(DataSource):
    def __init__(self, file_path: str):
        self._file_path = file_path

    def extract(self) -> list[Record]:
        with open(self._file_path) as f:
            raw = f.read()
        records: list[Record] = []
        for i, line in enumerate(raw.strip().split("\n")):
            if not line.strip():
                continue
            records.append(
                Record(
                    id=f"line-{i}",
                    text=line.strip(),
                    metadata={"source": self._file_path, "line": i},
                )
            )
        return records
