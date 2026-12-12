#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — entry program.

Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""
import os

LINE = (
    "Four billion years of tides, and the lights still blink on like "
    "they finally noticed me — five stars, would orbit again."
)


def main():
    # Gate: 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
