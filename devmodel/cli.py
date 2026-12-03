"""Command-line interface for devmodel statistics."""
from __future__ import annotations

import argparse
import sys

from . import __version__, stats


def build_parser():
    parser = argparse.ArgumentParser(
        prog="devmodel", description="Compute descriptive statistics."
    )
    parser.add_argument("values", nargs="*", type=float, help="numbers to summarize")
    parser.add_argument(
        "--stat",
        choices=["mean", "median"],
        default="mean",
        help="statistic to compute (default: mean)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"devmodel {__version__}",
        help="show the version and exit",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.values:
        parser.error("at least one value is required")
    fn = getattr(stats, args.stat)
    print(fn(args.values))
    return 0


if __name__ == "__main__":
    sys.exit(main())
