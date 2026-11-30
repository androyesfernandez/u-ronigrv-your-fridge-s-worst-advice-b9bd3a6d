#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes the smart mirror's terrible advice — a single line spoken to its
owner — to /output/entry.txt, byte-exact, with no trailing newline.
"""

import os
import sys

# The smart mirror's advice, exactly as given to its owner.
ADVICE = (
    "You should cancel all your meetings and take a nap "
    "\u2014 I already told your boss you're dead, "
    "so the hard part's done."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition's rules."""
    if not line:
        raise ValueError("line is empty")
    if line.strip() == "":
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        raise ValueError("line must not contain control characters")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> int:
    validate(ADVICE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ADVICE)

    # Read it back and confirm it is byte-identical to what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ADVICE.encode("utf-8"):
        raise SystemExit("verification failed: output is not byte-identical")

    print(f"Wrote {len(ADVICE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
