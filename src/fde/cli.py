"""CLI entry point for the FDE framework."""

import argparse
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Forward Deployed Engineer framework")
    parser.add_argument("--version", action="store_true", help="Show version")

    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser("run", help="Run an FDE scenario")
    run_parser.add_argument("scenario", help="Scenario module path")
    run_parser.add_argument("--config", "-c", help="Path to config file")

    list_parser = subparsers.add_parser("list", help="List available scenarios")

    args = parser.parse_args()

    if args.version:
        from fde import __version__
        print(f"fde v{__version__}")
        return

    if args.command == "run":
        _run_scenario(args.scenario, args.config)
    elif args.command == "list":
        _list_scenarios()
    else:
        parser.print_help()


def _run_scenario(scenario: str, config_path: str | None) -> None:
    from fde.deployment.runner import run_scenario
    run_scenario(scenario, config_path)


def _list_scenarios() -> None:
    import importlib
    import pkgutil
    import fde.scenarios
    seen: set[str] = set()
    print("Available scenarios:")
    for importer, modname, ispkg in pkgutil.iter_modules(fde.scenarios.__path__):
        if not ispkg:
            continue
        full = f"fde.scenarios.{modname}"
        if full in seen:
            continue
        seen.add(full)
        try:
            mod = importlib.import_module(full)
            desc = getattr(mod, "__doc__", "") or ""
            first_line = desc.strip().split("\n")[0] if desc else modname
            print(f"  {modname:20s} {first_line}")
        except Exception as e:
            print(f"  {modname:20s} [error: {e}]")


if __name__ == "__main__":
    main()
