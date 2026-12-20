"""Generate the one-line alarm clock review entry for make.fun."""

from __future__ import annotations

import os
from pathlib import Path

REVIEW = (
    "5 stars: its 9V battery backup survived a blackout just to shriek at"
    " 6:00 AM\u2014my fridge died, this thing ran on spite."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
