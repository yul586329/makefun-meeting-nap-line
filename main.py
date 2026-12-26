#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: The Funniest One-Line Excuse for Falling Asleep in a Meeting."""

import os
from pathlib import Path

ENTRY = 'Sorry, I was not asleep, I was stress-testing the new quiet-quitting policy from inside the meeting.'
LIMIT = 160


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
