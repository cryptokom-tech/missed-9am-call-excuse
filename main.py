#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one original, believable, funny one-line excuse for missing a
9 AM call to /output/entry.txt (1-120 chars, single line, UTF-8).
"""
import os
import sys

LINE = "Sorry \u2014 my cat sat on my laptop and somehow joined a different meeting as me."


def valid(line: str) -> bool:
    """Gate: one non-blank line of 1-120 characters, no surrounding padding."""
    return bool(line.strip()) and line == line.strip() and "\n" not in line and 1 <= len(line) <= 120


def main() -> int:
    if not valid(LINE):
        print("invalid entry line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
