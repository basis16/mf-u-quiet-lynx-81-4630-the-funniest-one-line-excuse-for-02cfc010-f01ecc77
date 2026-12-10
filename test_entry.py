#!/usr/bin/env python3
"""Local test for the late-excuse entry.

Runs main.py, then asserts /output/entry.txt is exactly one line,
1-120 characters, valid UTF-8, and not only whitespace.
"""

import os
import subprocess
import sys

REPO = os.path.dirname(os.path.abspath(__file__))
OUT = "/output/entry.txt"

# The exact entry main.py must produce (84 characters, one line).
EXPECTED_LINE = "Sorry I'm late — I stopped to help a goose cross the road, and now it lives with me."


def main() -> int:
    if os.path.exists(OUT):
        os.remove(OUT)
    result = subprocess.run(
        [sys.executable, os.path.join(REPO, "main.py")],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"FAIL: main.py exited {result.returncode}: {result.stderr.strip()}")
        return 1
    with open(OUT, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on invalid UTF-8
    lines = text.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert 1 <= len(line) <= 120, f"line length {len(line)} out of 1-120"
    assert line.strip(), "line is only whitespace"
    # Pin the entry itself: exact text, exact length, one trailing newline.
    assert line == EXPECTED_LINE, f"entry text changed: {line!r}"
    assert len(line) == 84, f"expected 84 chars, got {len(line)}"
    assert text.endswith("\n") and not text.endswith("\n\n"), (
        "output must end with exactly one newline"
    )
    assert raw == (EXPECTED_LINE + "\n").encode("utf-8"), "output bytes differ"
    print(f"PASS: 1 line, {len(line)} chars: {line!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
