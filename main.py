#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one line, at most 140 characters.

Writes the forecast to entry.txt in MAKEFUN_OUTPUT_DIR (falling back to
OUT_DIR). Standard library only. Deterministic: the same line every run.
"""

import os
from pathlib import Path

LINE = "April 2027: fertilizer triples to $1,900 a ton, and a farmer ploughs his wheat back under, telling his son, 'Cheaper to grow nothing.'"


def output_dir() -> Path:
    """The directory the grader gives us, or OUT_DIR as a fallback."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not directory:
        raise SystemExit(
            "chaos-forecast: set MAKEFUN_OUTPUT_DIR (or OUT_DIR) to the output directory"
        )
    return Path(directory)


def validate(line: str) -> None:
    """The gate: 1 to 140 characters, not only white space."""
    if not line.strip():
        raise SystemExit("chaos-forecast: line must not be only white space")
    if len(line) > 140:
        raise SystemExit(
            f"chaos-forecast: line is {len(line)} characters, over the 140 cap"
        )


def verify_written(entry: Path, line: str) -> None:
    """Read the file back: it must hold exactly the line, byte for byte."""
    written = entry.read_text(encoding="utf-8")
    if written != line:
        raise SystemExit("chaos-forecast: entry.txt does not match the line")


def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    entry = out / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    verify_written(entry, LINE)
    print(f"chaos-forecast: wrote {entry} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
