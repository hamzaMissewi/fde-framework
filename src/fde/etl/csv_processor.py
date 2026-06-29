import csv
from fde.core.data_source import DataSource, Record


class CsvProcessor(DataSource):
    def __init__(self, raw_csv: str):
        self._raw_csv = raw_csv

    def extract(self) -> list[Record]:
        reader = csv.DictReader(self._raw_csv.strip().split("\n"))
        records: list[Record] = []
        for row in reader:
            if not row.get("ShipmentID") or not row.get("Status"):
                continue
            structured_text = (
                f"Shipment ID {row['ShipmentID']} containing {row['ItemType']} "
                f"is currently {row['Status']}. Route: {row['Origin']} to {row['Destination']}. "
                f"Notes: {row['InternalNotes']}"
            )
            records.append(
                Record(id=row["ShipmentID"], text=structured_text, metadata=row)
            )
        return records
