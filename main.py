#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-app bio line, as the vacuum itself would post it,
to /output/entry.txt. Deterministic: same bytes on every run.
"""

import os

BIO = (
    "6'0\" in my dreams, 3 inches tall in real life. I eat crumbs, chase "
    "dust bunnies, and always come home to my dock. I ate your sock once. "
    "I'd do it again."
)


def main() -> None:
    assert 1 <= len(BIO) <= 160, f"bio is {len(BIO)} chars, gate needs 1-160"
    assert BIO.strip(), "bio must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
