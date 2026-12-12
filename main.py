"""Your laptop's last words, one line. Gate: 120 characters maximum."""

import os
from pathlib import Path

TEXT = "at 1% and somehow you're STILL opening Chrome. ok. goodbye then."
LIMIT = 120


def main() -> None:
    if len(TEXT) > LIMIT:
        raise SystemExit(f"{len(TEXT)} chars, over the {LIMIT} gate")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT), "characters total")


if __name__ == "__main__":
    main()
