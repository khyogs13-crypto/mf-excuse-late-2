#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The program writes exactly one line of text (max 120 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The text is a fixed, original one-line excuse decided at build time,
so every run produces the identical output.
"""

import os
import sys

EXCUSE = (
    "My neighbour's parrot learned my alarm sound "
    "and has been cancelling it since Tuesday."
)


def main() -> int:
    # Guard the gate before writing: exactly one line, 1-120 chars, not blank.
    if not (1 <= len(EXCUSE) <= 120):
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, must be 1-120")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
