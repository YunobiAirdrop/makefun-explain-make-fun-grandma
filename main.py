#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (or to the optional argv[1] path override).

Python 3.13 standard library only. No network access. Deterministic:
the same bytes are written on every run.

The explanation is built from labelled parts so every fact the
bounty asks for is easy to check at a glance:

* HOOK      — a picture a grandma knows at once (a village fair).
* WHO/WHAT  — people and their clever computer helpers build things.
* DO        — those things are entered in prize contests (bounties).
* OPEN      — the scores are out in the open for everyone to see.
* PAYOFF    — the best are paid real money, plus a warm, funny closer.
"""

import os
import sys

# Part 1 — the hook: a familiar picture, no jargon.
HOOK = "Grandma, picture a village fair: "

# Part 2 — who builds what: people and their clever computer helpers.
WHO_WHAT = "people and their clever computer helpers build little programs, "

# Part 3 — what they do with them: enter prize contests called bounties.
DO = "enter them in prize contests called bounties, "

# Part 4 — how it ends, openly: everyone can see the scores.
OPEN = "and everyone can see the scores out in the open "

# Part 5 — the payoff and the warm closer.
PAYOFF = "— the best ones win real money. Clever helpers, proud grandkids!"

ENTRY = HOOK + WHO_WHAT + DO + OPEN + PAYOFF


def main(argv):
    # The gate is 1-280 characters: refuse to write an entry that
    # could never be judged, instead of silently shipping it.
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry is {len(ENTRY)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
