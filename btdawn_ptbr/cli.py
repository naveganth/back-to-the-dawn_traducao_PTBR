"""Command line interface for the pt-BR builder.

AI-ASSISTED TOOLING: written with an AI coding assistant.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from .build import build_resources, verify_output
from .extract import extract_catalog
from .report import build_report

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "data" / "pt-BR.json"


def _print_summary(data: dict) -> None:
    for key, value in data.items():
        if key == "missing_catalog_assets" and not value:
            continue
        print(f"{key}: {value}")


def cmd_extract(args: argparse.Namespace) -> int:
    stats = extract_catalog(
        args.legacy,
        args.game_dir,
        args.out,
        base_resources=args.base_resources,
    )
    _print_summary(stats)
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    stats = build_resources(
        args.game_dir,
        args.catalog,
        args.out,
        base_resources=args.base_resources,
    )
    _print_summary(stats)
    if stats["missing_catalog_assets"]:
        print("warning: catalog names not found in this build:")
        for name in stats["missing_catalog_assets"]:
            print("  ", name)

    if not args.no_verify:
        print("verifying output...")
        result = verify_output(stats["output"], args.catalog, args.game_dir)
        print(f"objects: {result['objects']}")
        print(f"checked entries: {result['checked_entries']}")
        if result["problems"]:
            print(f"PROBLEMS: {len(result['problems'])}")
            for problem in result["problems"][:20]:
                print("  ", problem)
            return 1
        print("verify: ok")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    report = build_report(
        args.game_dir,
        args.catalog,
        args.out,
        base_resources=args.base_resources,
    )
    _print_summary(report["summary"])
    print(f"report: {report['out']}")
    return 0


def cmd_install(args: argparse.Namespace) -> int:
    game_dir = Path(args.game_dir)
    target = game_dir / "resources.assets"
    built = Path(args.built)
    if not built.is_file():
        print(f"error: built file not found: {built}", file=sys.stderr)
        return 1
    if not target.is_file():
        print(f"error: game file not found: {target}", file=sys.stderr)
        return 1

    backup = game_dir / "resources.assets.vanilla-backup"
    if not backup.exists():
        shutil.copy2(target, backup)
        print(f"backup: {backup}")
    else:
        print(f"backup already exists: {backup}")

    shutil.copy2(built, target)
    print(f"installed: {target}")
    print("Select English in-game to read Portuguese.")
    print(f"To restore: copy {backup.name} over resources.assets")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="btd-ptbr",
        description="Back to the Dawn pt-BR translation builder",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    game_dir_help = (
        "Folder that contains resources.assets and globalgamemanagers, "
        r'for example "...\Back To The Dawn_Data"'
    )

    extract = sub.add_parser("extract", help="build data/pt-BR.json from a legacy mod")
    extract.add_argument("--legacy", required=True, help="legacy translated resources.assets")
    extract.add_argument("--game-dir", required=True, help=game_dir_help)
    extract.add_argument("--out", default=str(DEFAULT_CATALOG), help="catalog output path")
    extract.add_argument(
        "--base-resources",
        help="vanilla resources.assets to read English from (default: game-dir/resources.assets)",
    )
    extract.set_defaults(func=cmd_extract)

    build = sub.add_parser("build", help="apply the catalog and write out/resources.assets")
    build.add_argument("--game-dir", required=True, help=game_dir_help)
    build.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="catalog JSON")
    build.add_argument("--out", default=str(ROOT / "out"), help="output folder")
    build.add_argument(
        "--base-resources",
        help="vanilla resources.assets to build from (default: game-dir/resources.assets)",
    )
    build.add_argument("--no-verify", action="store_true", help="skip the reload check")
    build.set_defaults(func=cmd_build)

    report = sub.add_parser("report", help="write a missing-translation report")
    report.add_argument("--game-dir", required=True, help=game_dir_help)
    report.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="catalog JSON")
    report.add_argument(
        "--out", default=str(ROOT / "reports" / "missing.json"), help="report path"
    )
    report.add_argument(
        "--base-resources",
        help="vanilla resources.assets to inspect (default: game-dir/resources.assets)",
    )
    report.set_defaults(func=cmd_report)

    install = sub.add_parser("install", help="back up the game file and install a build")
    install.add_argument("--game-dir", required=True, help=game_dir_help)
    install.add_argument(
        "--built",
        default=str(ROOT / "out" / "resources.assets"),
        help="built resources.assets",
    )
    install.set_defaults(func=cmd_install)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
