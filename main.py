#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Excuse for Being Late.

Writes exactly one line — the winning excuse, chosen after 20+ candidates
were compared pairwise — to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the line is hardcoded, no randomness, no network.
"""

import os

EXCUSE = "I was ready at 7:30, then my toddler hid my shoes in the oven \u2014 preheated to 200 degrees."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    if len(EXCUSE) > 120 or "\n" in EXCUSE:
        raise ValueError("excuse must be a single line of at most 120 characters")
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
