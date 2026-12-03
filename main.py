#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse - make.fun entry.

Writes one original funny line: the excuse for being late to work.
Python 3.13 standard library only, no network, no randomness,
deterministic output.

Revision (v2): the draft read "Sorry I'm late, my lift stopped at
every floor because someone pressed all the buttons and got out on
the first one." Three real changes, not a retype:
- comma after "Sorry I'm late" becomes an em dash: a spoken pause,
  the way someone actually starts an excuse at the office door;
- "stopped at every floor because" becomes "stopped on every floor:
  someone pressed..." — the colon drops the clunky "because" and
  tightens the delivery;
- "got out on the first one" becomes "got out on floor one,
  waving": "floor one" is drier and shorter, and the added "waving"
  gives the joke a third beat — the button-presser doesn't just
  leave at floor one, they wave goodbye, which is the extra insult
  that lands the laugh.
"""

import os

ENTRY = "Sorry I'm late — the lift stopped on every floor: someone pressed all the buttons, then got out on floor one, waving."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
