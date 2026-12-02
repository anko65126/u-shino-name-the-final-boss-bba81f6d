#!/usr/bin/env python3
"""Write one final boss name, three words, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The name is inside the contest's 1-60
character gate and its one-to-three-words rule. It carries its menace
without explaining itself: every player has sat through one, nobody
has ever beaten one, and the fight cannot start until it finishes.
"""

import os

# The boss every player dreads, and the one fight with no skip button:
# the last encounter is a scene you have to sit through to reach it.
# The name uses 24 of the 60 characters: three words, nothing else.
ENTRY = "The Unskippable Cutscene"

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 60


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-60")
    if not 1 <= len(ENTRY.split()) <= 3:
        raise ValueError("entry must be one to three words")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
