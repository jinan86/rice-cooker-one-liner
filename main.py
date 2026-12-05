"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single one-liner, in the rice cooker's own voice, to
/output/entry.txt. Deterministic: the same bytes on every run.
Pure Python 3 standard library, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Seven years on this counter, and every night you still lift "
    "my lid mid-steam like the burn is my fault."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
