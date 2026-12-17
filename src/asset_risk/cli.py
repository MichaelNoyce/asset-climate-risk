"""Command-line interface: asset-risk run --company <name>."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from asset_risk.config import ConfigError, load_company, load_settings
from asset_risk.pipeline import run


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="asset-risk", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    run_parser = commands.add_parser("run", help="run the pipeline for one company")
    run_parser.add_argument("--company", required=True, help="file name in config/companies/")
    run_parser.add_argument("--config-dir", type=Path, default=Path("config"))
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run(load_company(args.config_dir, args.company), load_settings(args.config_dir))
    except (ConfigError, NotImplementedError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0
