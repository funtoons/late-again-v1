#!/usr/bin/env python3
"""Write a one-line excuse for being late to work."""

import os

ENTRY = (
    "I got here at 8:58, saw nobody, figured I had the wrong day, "
    "and waited in my car until being late was no longer in doubt."
)


def write_entry(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    assert 1 <= len(ENTRY) <= 159
    try:
        write_entry("/output")
    except OSError:
        # Local fallback only, so the entry can be tested off-platform.
        write_entry("./output")


if __name__ == "__main__":
    main()
