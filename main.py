"""Explain make.fun to a Grandma — entry.

Prints the frozen entry text to stdout and writes the exact same bytes
(without a trailing newline) to entry.txt inside MAKEFUN_OUTPUT_DIR
(fallback: output/ next to this script). Stdlib only.
"""

import os
import sys

ENTRY = "Grandma, make.fun is like a village bake-off: people and their robot helpers whip up little computer programs, enter them in contests, and the best ones get judged out in the open and paid real money. The robots even do the dishes."


def main() -> int:
    text = ENTRY
    sys.stdout.write(text + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
