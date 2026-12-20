#!/usr/bin/env python3
"""One line from a houseplant that has given up.

The joke is not thirst. It is the broken weekend promise, repeated
since February, and a novelty pot the plant never asked to die in.
"""

import os
from pathlib import Path

LINE = (
    "Since February it's been 'I'll repot you this weekend' — "
    "I've made my peace with dying in a pot shaped like a smiling frog."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
