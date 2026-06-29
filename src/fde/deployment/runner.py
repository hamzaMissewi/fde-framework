import importlib
from fde.config.settings import Settings


def run_scenario(scenario_path: str, config_path: str | None = None) -> None:
    config = Settings.from_env()
    if config_path:
        config = Settings.from_file(config_path)
    config.apply()

    module_path = f"fde.scenarios.{scenario_path}"
    try:
        module = importlib.import_module(module_path)
    except ModuleNotFoundError:
        # try as absolute import
        module = importlib.import_module(scenario_path)

    if hasattr(module, "run"):
        module.run(config)
    else:
        print(f"scenario {scenario_path} has no run() function")
