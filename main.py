#!/usr/bin/env python3
"""Write the toddler one-line negotiation entry to entry.txt."""

import os
from pathlib import Path

LINE = "I'll sleep tomorrow; tonight my blanket hired me to guard it all night."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
