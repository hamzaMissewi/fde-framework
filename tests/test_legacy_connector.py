import tempfile
import os

from fde.etl.legacy_connector import LegacyConnector


def test_reads_lines():
    content = "line one\nline two\nline three\n"
    with tempfile.NamedTemporaryFile(mode="w", delete=False) as f:
        f.write(content)
        path = f.name
    try:
        connector = LegacyConnector(path)
        records = connector.extract()
        assert len(records) == 3
        assert records[0].text == "line one"
        assert records[2].text == "line three"
    finally:
        os.unlink(path)
