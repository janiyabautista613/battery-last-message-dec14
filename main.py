#!/usr/bin/env python3
"""Write the one-line last message for the make.fun battery bounty."""

import os
from pathlib import Path

LINE = (
    "Phone's at 1%, so listen: stop watering the fridge plant — "
    "it's plastic, and it has been since March."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
