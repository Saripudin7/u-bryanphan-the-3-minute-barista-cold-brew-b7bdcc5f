#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew — writes one recipe line to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "100g coarse coffee + 500g cold water in a jar; stir, steep 16h in fridge, "
    "paper-filter, dilute 1:1. Secret: never squeeze grounds; bitterness hides there."
)

# Gate guard: UTF-8 text of 1-180 characters, a single line.
assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
assert "\n" not in LINE, "line must be one line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
