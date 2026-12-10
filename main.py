#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line — an original, funny excuse for being late —
to /output/entry.txt. Standard library only, no network, no dependencies.

Competition gate (program/v1): the output file must hold exactly one
line of 1-120 characters. The excuse below is 84 characters, so it
fits the gate with room to spare.
"""

import os

# The entry itself: one original one-line excuse, 84 characters.
# Do not change this string — the competition scores this exact line.
EXCUSE = "Sorry I'm late — I stopped to help a goose cross the road, and now it lives with me."

# Where the grader looks for the entry.
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the excuse as the single line of /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # One line, terminated by a single newline.
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
