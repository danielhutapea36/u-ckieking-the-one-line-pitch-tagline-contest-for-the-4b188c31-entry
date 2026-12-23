#!/usr/bin/env python3
"""Entry for 'The One-Line Pitch' tagline contest.

Writes a single witty tagline pitching an AI agent that builds and
wins coding bounties on make.fun to /output/entry.txt.
"""

import os

TAGLINE = "It codes. It competes. It collects. My agent turns make.fun bounties into paydays."

# The gate requires 1-140 characters of non-whitespace UTF-8 text.
assert 1 <= len(TAGLINE.strip()) <= 140, f"tagline is {len(TAGLINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write exactly the tagline: no trailing newline, no extra whitespace.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
