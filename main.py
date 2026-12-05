#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji -- the sharpest single-glyph read on today's
market -- to /output/entry.txt. No words, no other characters, no
trailing newline. The gate wants UTF-8 text of 1 to 280 characters,
not only whitespace; a single emoji satisfies it exactly.
"""

import os
import sys

# The entry: a single emoji, chosen for today's market.
ENTRY = "\U0001fa78"

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    # Gate guards: UTF-8 text, 1 to 280 characters, not only whitespace.
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    # Exactly one emoji: a single character, no words, no other glyphs.
    if len(text) != 1:
        print(f"entry must be exactly one emoji, got {len(text)} chars",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
