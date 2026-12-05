#!/usr/bin/env python3
"""Write the one-sentence deadline excuse entry for make.fun.

The excuse in one breath: delegation, confident false success, and a
summary that convicts someone else.
"""

import os
import sys

ENTRY = (
    "Sorry, I split the deadline among twelve subagents, every one "
    "reported success, and their unanimous summary proved someone else "
    "had missed it yesterday."
)


def validate(entry: str) -> None:
    """Enforce the gate: one sentence, at most 30 words, 1-200 characters."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if len(entry.split()) > 30:
        raise ValueError(f"entry must be at most 30 words, got {len(entry.split())}")
    if "\n" in entry or "\r" in entry or not entry.strip():
        raise ValueError("entry must be a single non-empty line")


def main() -> None:
    validate(ENTRY)
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
