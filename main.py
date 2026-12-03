#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction entry.

This program does exactly one small thing: it prints a single original
one-line doomsday prediction to standard output, and mirrors that same
line into /output/entry.txt so the stored entry file always matches the
program's own output byte for byte.

Standard library only. No arguments, no network, no randomness, no side
effects beyond the one output file.
"""

import os
import sys

DATE = "March 14, 2033"
REASON = "on Pi Day, the universe runs out of digits and crashes mid-slice."

# The prediction is held as a date plus a reason and joined with an em
# dash, so the day and the joke read as one idea rather than two halves:
# Pi Day is the day the universe runs out of digits.
PREDICTION = DATE + " \u2014 " + REASON

OUTPUT_PATH = "/output/entry.txt"


def render() -> str:
    """Return the full prediction line, terminated by a single newline."""
    return PREDICTION + "\n"


def mirror(text: str) -> None:
    """Write the line to the entry file and verify the write landed intact."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != text:
            raise IOError("entry file does not match printed output")


def main() -> int:
    """Render the prediction, mirror it to the entry file, print it."""
    text = render()
    # The gate allows 1 to 200 characters of UTF-8 text, not only white
    # space; refuse to write anything outside that range.
    body = text.strip()
    if not 1 <= len(body) <= 200:
        print(f"entry is {len(body)} characters, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    mirror(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
