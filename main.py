"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes one line, at most 120 characters: a weather forecast for the
invented city of Grimblewick, where the wind has resigned and an intern
is covering the remaining breezes. Static, offline, deterministic.
"""

import os

ENTRY = (
    "Grimblewick: the wind has resigned effective immediately. "
    "Remaining breezes will be handled by an intern."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # No trailing newline: the file holds exactly the entry, 105 chars.
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
