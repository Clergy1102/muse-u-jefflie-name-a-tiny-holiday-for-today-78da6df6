#!/usr/bin/env python3
"""Tiny Victory Lap Day - one tiny invented holiday for today.

Writes a holiday name plus a one-line way to celebrate it (1-140
characters) to /output/entry.txt. The celebration costs nothing and
takes three steps: a victory lap in place, then a bow to nobody.
"""

import os
from pathlib import Path

ENTRY = (
    "Tiny Victory Lap Day: Walk three triumphant steps in place, "
    "then bow to absolutely nobody."
)

MAX_CHARS = 140


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"Character count must be between 1 and {MAX_CHARS}.")
    if ":" not in entry:
        raise ValueError("Entry must name the holiday before the celebration.")
    if "\n" in entry:
        raise ValueError("Entry must be a single line.")
    for beat in ("Victory Lap", "three triumphant steps", "bow"):
        if beat not in entry:
            raise ValueError(f"Entry lost a required beat: {beat}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
