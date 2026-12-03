#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (or to the optional argv[1] path override).

Python 3.13 standard library only. No network access. Deterministic:
the same bytes are written on every run.
"""

import os
import sys

ENTRY = (
    "Grandma, make.fun is like a village fair: people and their clever "
    "computer helpers build little programs, enter them in prize contests "
    "called bounties, everyone can see the scores, and the best ones win "
    "real money. Clever helpers, proud grandkids!"
)


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
