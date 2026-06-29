import os
import tempfile
import json

from fde.config.settings import Settings


def test_from_env_defaults():
    s = Settings.from_env()
    assert s.model == "gpt-4o"
    assert s.temperature == 0.2


def test_from_file():
    data = {"model": "gpt-4o-mini", "temperature": 0.5}
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        path = f.name
    try:
        s = Settings.from_file(path)
        assert s.model == "gpt-4o-mini"
        assert s.temperature == 0.5
    finally:
        os.unlink(path)


def test_apply_sets_env():
    s = Settings(openai_api_key="test-key-123")
    s.apply()
    assert os.environ["OPENAI_API_KEY"] == "test-key-123"
