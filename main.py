#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes the single-line entry to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "One packet, one teaspoon of dried porcini powder dusted over the "
    "steaming noodles: they turn forest-dark and velvety, steam rising "
    "earthy, woodsy and deeply savoury."
)


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        print(f"entry must be 1-180 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.endswith(".") or text.count(".") != 1:
        print("entry must be one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
