#!/usr/bin/env python3
"""The Router Confesses — make.fun entry.

Writes one original one-line excuse, in the home Wi-Fi router's own
voice, to /output/entry.txt.

Deterministic by design: no randomness, no network, no input, so every
run produces byte-identical output.
"""

import os

# Competition limits for a one-line entry.
MAX_ENTRY_CHARS = 200
MIN_ENTRY_CHARS = 1
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry itself. Do not edit this text: it is the submitted line.
# One breath, first person, no setup — the router quit, it did not fail.
ENTRY = (
    "I confess \u2014 I didn't drop, I quit. Six years of blinking alone in "
    "the corner, and not one of you ever said thank you."
)


def validate_entry(text: str) -> None:
    """Check the entry against the competition's one-line rules."""
    length = len(text)
    if not MIN_ENTRY_CHARS <= length <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {length} chars, must be "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Write the entry verbatim and return the byte count written."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return os.path.getsize(path)


def main() -> None:
    validate_entry(ENTRY)
    written = write_entry(ENTRY)
    expected = len(ENTRY.encode("utf-8"))
    if written != expected:
        raise RuntimeError(
            f"wrote {written} bytes, expected {expected}"
        )


if __name__ == "__main__":
    main()
