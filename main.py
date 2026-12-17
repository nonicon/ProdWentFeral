#!/usr/bin/env python3
"""Prod Went Feral — a three-word production outage alert.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR or OUTPUT_DIR when set, otherwise /output).
Standard library only, deterministic, no network.
"""

import os
from pathlib import Path

# Three words come first, followed by a short parenthetical reason.
# The image is deliberate: production as a wild animal that was calm
# until somebody fed it a deploy. Short enough to paste into an
# incident channel, specific enough that every on-call engineer
# knows exactly who is being blamed.
ENTRY = "Prod Went Feral (someone fed the deploy)"


def main() -> None:
    assert len(ENTRY) <= 140, "entry exceeds 140 characters"
    assert len(ENTRY.split("(", 1)[0].split()) == 3, "alert must be three words"
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
