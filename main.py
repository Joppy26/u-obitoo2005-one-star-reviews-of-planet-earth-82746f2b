#!/usr/bin/env python3
"""Write the one-line 1-star review of Planet Earth to entry.txt.

Deterministic: standard library only, no randomness, no clock, no network.
Writes exactly one line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "One star. Stunning views, but the climate control is broken, the rent is your entire life, and checkout is non-refundable."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
