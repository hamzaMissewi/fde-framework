from fde.core.data_source import Record
from fde.etl.transformer import Transformer


def test_no_steps_returns_original():
    t = Transformer()
    r = Record(id="1", text="hello")
    result = t.transform(r)
    assert result is r


def test_filter_step():
    t = Transformer()
    t.add_step(lambda r: None if "bad" in r.text else r)
    records = [Record(id="1", text="good"), Record(id="2", text="bad")]
    result = t.transform_all(records)
    assert len(result) == 1
    assert result[0].id == "1"


def test_chained_steps():
    t = Transformer()
    t.add_step(lambda r: Record(id=r.id, text=r.text.upper(), metadata=r.metadata) if r else None)
    t.add_step(lambda r: Record(id=r.id, text=r.text + "!", metadata=r.metadata) if r else None)
    r = Record(id="1", text="hello")
    result = t.transform(r)
    assert result is not None
    assert result.text == "HELLO!"
