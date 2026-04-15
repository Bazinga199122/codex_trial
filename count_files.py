#!/usr/bin/env python3
"""Count files in a directory with an optional filename pattern."""

from __future__ import annotations

import argparse
from pathlib import Path


def count_files(root: Path, pattern: str, recursive: bool) -> int:
    iterator = root.rglob(pattern) if recursive else root.glob(pattern)
    return sum(1 for path in iterator if path.is_file())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Count files under a directory that match a filename pattern."
    )
    parser.add_argument("directory", help="Directory to search")
    parser.add_argument(
        "--pattern",
        default="*",
        help="Filename pattern, for example '*R' or '*.fastq.gz'",
    )
    parser.add_argument(
        "--no-recursive",
        action="store_true",
        help="Only count files directly under the target directory",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    root = Path(args.directory)
    if not root.exists():
        parser.error(f"Directory does not exist: {root}")
    if not root.is_dir():
        parser.error(f"Path is not a directory: {root}")

    total = count_files(root, args.pattern, recursive=not args.no_recursive)
    print(total)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
