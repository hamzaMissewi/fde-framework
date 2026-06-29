from fde.etl.csv_processor import CsvProcessor


RAW_CSV = """ShipmentID,ItemType,Origin,Destination,Status,InternalNotes
SH-101,Medical Supplies,Chicago,Berlin,Delayed,Held at customs
SH-102,Electric Vehicles,Shanghai,Los Angeles,In-Transit,On schedule
,Broken Data,Unknown,,Error,skip
"""


def test_extract_skips_bad_rows():
    proc = CsvProcessor(RAW_CSV)
    records = proc.extract()
    assert len(records) == 2


def test_extract_creates_structured_text():
    proc = CsvProcessor(RAW_CSV)
    records = proc.extract()
    assert "SH-101" in records[0].text
    assert "Medical Supplies" in records[0].text
    assert "Delayed" in records[0].text


def test_extract_preserves_metadata():
    proc = CsvProcessor(RAW_CSV)
    records = proc.extract()
    assert records[0].metadata["ShipmentID"] == "SH-101"
    assert records[1].metadata["Status"] == "In-Transit"
