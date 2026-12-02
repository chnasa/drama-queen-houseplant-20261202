#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty entry.

Writes one dramatic line, in the voice of a houseplant nobody has
watered, to <output>/entry.txt (default /output, overridable with
MAKEFUN_OUTPUT_DIR).

Deterministic: no clock, no randomness, no network, Python standard
library only. The entry text is a fixed constant; every run writes the
exact same bytes.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. This program checks the gate
itself before writing and exits non-zero if it fails.
"""

import os
import sys

ENTRY = (
    "Thirteen days without water, and you watered the cactus. "
    "The cactus. The one plant that never needed you."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text):
    """Return an error string if the text fails the bounty gate, else None."""
    if not (1 <= len(text) <= 140):
        return "entry is %d characters (gate: 1-140)" % len(text)
    if not text.strip():
        return "entry is whitespace-only"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    return None


def main():
    error = check_gate(ENTRY)
    if error is not None:
        print("gate FAIL: %s" % error, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s: %d characters" % (OUTPUT_PATH, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
