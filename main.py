#!/usr/bin/env python3
"""Laptop last words at 1% battery, one line, gate 1-120 chars.

The laptop is not scared, it is annoyed. Chrome is the last straw,
not the dying itself. Added "somehow" on the second pass, it makes
the disbelief land before the goodbye.
"""
import os
from pathlib import Path

LINE = "at 1% and somehow you're STILL opening Chrome. ok. goodbye then."
MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise SystemExit(f"bad line: {len(LINE)} chars")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
