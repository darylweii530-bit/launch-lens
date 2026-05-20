from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .scanner import scan_repository
from .report import render_markdown, render_terminal

VALID_PROFILES = ["cli", "library", "app", "research", "security-poc"]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="launch-lens",
        description="Check whether an open-source repository is ready to launch.",
    )
    parser.add_argument(
        "--path",
        default=".",
        help="Repository path to scan. Defaults to current directory.",
    )
    parser.add_argument(
        "--profile",
        default="cli",
        choices=VALID_PROFILES,
        help="Project profile used to tune checks and suggestions.",
    )
    parser.add_argument(
        "--output",
        default="launch-report.md",
        help="Markdown report output path. Defaults to launch-report.md.",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI colors in terminal output.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    repo_path = Path(args.path).expanduser().resolve()
    if not repo_path.exists() or not repo_path.is_dir():
        parser.error(f"--path must be an existing directory: {repo_path}")

    result = scan_repository(repo_path, args.profile)
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = repo_path / output_path
    output_path.write_text(render_markdown(result), encoding="utf-8")

    print(render_terminal(result, color=not args.no_color))
    print(f"\nReport written to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
