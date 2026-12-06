#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line, in the rice cooker's own voice, to /output/entry.txt.
Deterministic: identical bytes on every run. Pure Python 3 standard
library, no network, no clock, no randomness.
"""

import os

ENTRY = "Seven years on this counter, and every night you still lift my lid mid-steam like the burn is my fault."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def validate(text: str) -> None:
    """Guard the entry: one non-empty line, at most 199 characters."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 199:
        raise ValueError("entry must be at most 199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(path: str = OUTPUT_PATH) -> str:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main() -> int:
    validate(ENTRY)
    path = write_entry()
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
