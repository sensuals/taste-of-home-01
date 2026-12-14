"""Taste of Home: One Line, One Trick.

Writes the single home recipe line to /output/entry.txt.
The line names the dish (Dad's mashed potatoes) and the one trick
that makes it taste like home: spooning a butter crater into the
steaming middle for the gravy to pool in, while everyone pretends
their first spoonful is not aimed straight at it.
"""

import os

ENTRY = (
    "Dad's mashed potatoes taste like home when he spoons a butter "
    "crater into the steaming middle for gravy to pool in, and we "
    "all pretend our first spoonfuls aren't aimed straight at it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Mirror the sealed gate: one UTF-8 line, 1-200 chars, not blank."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
