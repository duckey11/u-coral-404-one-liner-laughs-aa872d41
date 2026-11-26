#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single funny line (at most 200 characters) to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

JOKE = (
    "I bought a smart mirror that compliments me every morning; "
    "yesterday it paused, sighed, and said, 'You look... rested.'"
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
