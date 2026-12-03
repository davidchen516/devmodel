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
        choices=["mean", "median", "mode"],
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
    result = fn(args.values)
    if args.stat == "mode":
        # Values are parsed as floats; display integral modes as ints so
        # `--stat mode 1 2 2 3` prints `[2]` rather than `[2.0]`.
        result = [int(v) if v.is_integer() else v for v in result]
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
