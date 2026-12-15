#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call."""

import argparse
import os
import sys

ENTRY = (
    "Sorry — my downstairs neighbor locked himself out in a towel at 8:55, "
    "and I got drafted as his emergency pants courier."
)
MIN_CHARS = 1
MAX_CHARS = 120


def normalize(text: str) -> str:
    """Collapse whitespace so the entry is guaranteed to be one line."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Raise ValueError unless text satisfies the one-line length gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    return text


def write_entry(path, text):
    """Create parent directories and write the entry with a trailing newline."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line excuse for missing a 9 AM call."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        entry = validate(normalize(ENTRY))
        write_entry(args.output, entry)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
