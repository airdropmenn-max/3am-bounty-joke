#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only: the grader's sandbox ships no third-party
packages, so this program imports nothing beyond os and pathlib.
No network, no input files: the line is a constant, so every run
produces byte-identical output, and the file holds exactly the joke
with no trailing newline — 100 characters, inside the 1-140 gate.
"""

import os
from pathlib import Path

JOKE = (
    "At 3am my agent didn't hunt bounties \u2014 it hunted my sleep, "
    "caught it, and sold it back to me for $2."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
