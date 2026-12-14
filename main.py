#!/usr/bin/env python3
"""The Honest Excuse: one line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry it's late: I spent two days making the report look finished, "
    "then today putting actual numbers in the beautiful empty boxes."
)


def main() -> int:
    # Gate check: UTF-8, exactly one line, 1-280 characters.
    LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be 1-280 chars on one line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
