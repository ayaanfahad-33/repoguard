"""Command-line interface."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from repoguard import __version__
from repoguard.checks import audit_repository
from repoguard.report import to_json, to_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repoguard",
        description="Audit repository hygiene using transparent, offline file-presence checks.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("path", nargs="?", default=".", help="Repository directory (default: current directory)")
    parser.add_argument("--format", choices=("text", "json", "markdown"), default="text")
    parser.add_argument("--output", help="Write the report to this file instead of stdout")
    parser.add_argument("--fail-under", type=int, metavar="PERCENT", help="Exit with code 1 if score is below this percentage")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.fail_under is not None and not 0 <= args.fail_under <= 100:
        print("error: --fail-under must be between 0 and 100", file=sys.stderr)
        return 2
    try:
        report = audit_repository(args.path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        output = to_json(report)
    elif args.format == "markdown":
        output = to_markdown(report)
    else:
        rows = [f"RepoGuard — {report['repository']}",
                f"Health score: {report['score']}/{report['maximum_score']} ({report['percentage']}%)", ""]
        rows.extend(f"[{item['status'].upper():7}] {item['title']} ({item['points']}/{item['maximum']})"
                    for item in report["findings"])
        output = "\n".join(rows) + "\n"

    if args.output:
        destination = Path(args.output).expanduser()
        try:
            destination.write_text(output, encoding="utf-8")
        except OSError as exc:
            print(f"error: could not write report to {destination}: {exc}", file=sys.stderr)
            return 2
    else:
        sys.stdout.write(output)

    return 1 if args.fail_under is not None and report["percentage"] < args.fail_under else 0


if __name__ == "__main__":
    raise SystemExit(main())
