#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — entry program (Python 3.13, stdlib only).

Writes one original one-line apology a smart speaker gives its owner after
mishearing them, to /output/entry.txt.

The apology: "Sorry, I heard 'turn it down' — I turned down your thermostat,
your job offer, and, on reflection, you." The joke is a misheard command
escalated in three steps — thermostat (the room), job offer (the life),
you (the owner) — each bigger than the last, with the undercut landing on
the owner themself in the final three words. It is the device
speaking, it apologises up front, it names the mishearing, and at 103
characters it is well inside the 140 gate — the shorter text also wins the
size tie-break.
"""

import os
from pathlib import Path

APOLOGY = (
    "Sorry, I heard 'turn it down' — I turned down your thermostat, "
    "your job offer, and, on reflection, you."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not 1 <= len(APOLOGY) <= 140:
        raise SystemExit(f"apology must be 1-140 characters, got {len(APOLOGY)}")
    (out_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    main()
