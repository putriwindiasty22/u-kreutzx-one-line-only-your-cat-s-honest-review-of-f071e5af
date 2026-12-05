#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human -- one line, at most
120 characters -- to /output/entry.txt and self-checks the gate
before writing: exactly one line, 1-120 characters, UTF-8, not
only whitespace.
"""

import os
import sys

ENTRY = (
    "Kibble's late, doors stay locked, my bed is a warm laptop, "
    "and the 3am zoomies curfew is unenforceable \u2014 two stars."
)

MAX_CHARS = 120


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS}-char gate",
            file=sys.stderr,
        )
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {out_path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
