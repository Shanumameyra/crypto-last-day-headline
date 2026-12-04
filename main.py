#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (one line, 1-200 chars) to /output/entry.txt.
Deterministic: the same headline on every run.
"""

import os
import sys

HEADLINE = (
    "CRYPTO, 17, DIES PEACEFULLY; FAMILY ASKS THAT IN LIEU OF FLOWERS, "
    "YOU SEND REAL MONEY"
)


def main() -> int:
    text = HEADLINE.strip()
    # One line only: the judge reads a single headline, no explanation.
    if "\n" in text or "\r" in text:
        print("headline must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 200):
        print(f"headline length {len(text)} out of gate range 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("headline is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
