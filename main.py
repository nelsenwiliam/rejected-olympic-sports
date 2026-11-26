#!/usr/bin/env python3
"""Rejected Olympic Sports — one-line entry.

Writes the chosen one-liner to /output/entry.txt (the harness gate
requires UTF-8 text of 1 to 200 characters, a single line).
Pure standard library.
"""

import os

LINE = (
    "Underwater chess: players hold their breath between moves; "
    "the first to surface forfeits, the second to drown wins on time."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back to prove the file on disk is exactly the line we judged.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
