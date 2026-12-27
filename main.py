#!/usr/bin/env python3
"""One Star, Full Volume.

A single-line restaurant review of dinner, written by the kitchen smoke
detector that watched it happen. The line won a blind 10-variant
tournament; see TOURNAMENT.md for the bracket and revision notes.

Writes the line (plus a trailing newline) to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR``, falling back to ``$OUTPUT_DIR`` and then
``/output``, and prints it. Standard library only, fully offline.
"""

import os
import re
import sys
from pathlib import Path

LINE = "One star: no chef's kiss, just my full-volume scream, charcoal chicken, and a cook waving a towel at me like that fixes dinner."

MAX_CHARS = 160
_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w")


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-liner rules."""
    if not line.strip():
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if _LINK_OR_HANDLE.search(line):
        raise SystemExit("entry must not contain links or handles")


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    validate(LINE)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
