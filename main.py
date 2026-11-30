#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry.

Prints the one-line excuse (max 120 characters) from excuse.txt,
resolved relative to this file so it works from any working directory.
"""

import sys
from pathlib import Path

MAX_CHARS = 120


def load_excuse() -> str:
    """Read the single-line excuse stored next to this script."""
    excuse_path = Path(__file__).with_name("excuse.txt")
    text = excuse_path.read_text(encoding="utf-8").strip()
    return text


def validate_excuse(text: str) -> None:
    """The bounty requires exactly one line of at most 120 characters."""
    if not text:
        raise ValueError("excuse.txt is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def excuse_stats(text: str) -> str:
    """One-line summary of the entry for the run log (stderr only)."""
    words = len(text.split())
    return f"{len(text)} chars, {words} words, 1 line (limit {MAX_CHARS})"


def main() -> int:
    excuse = load_excuse()
    try:
        validate_excuse(excuse)
    except ValueError as err:
        print(f"invalid excuse: {err}", file=sys.stderr)
        return 1
    print(excuse)
    print(excuse_stats(excuse), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
