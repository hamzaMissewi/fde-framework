_scenarios: dict[str, str] = {}


def register(name: str, description: str) -> None:
    _scenarios[name] = description


def list_scenarios() -> dict[str, str]:
    return dict(_scenarios)
