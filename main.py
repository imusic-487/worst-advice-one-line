#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "'Just wing the toast,' Dad said — I winged my sister's ex's name "
    "into her wedding speech, twice, and I'm still banned from microphones."
)


def main() -> None:
    text = ENTRY + "\n"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return
        except OSError:
            pass
    fallback = Path(__file__).resolve().parent / "entry.txt"
    fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
