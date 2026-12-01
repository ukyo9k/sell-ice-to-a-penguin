#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single 128-character pitch line to /output/entry.txt, validating
it against the competition gate first: UTF-8 text, 1-199 characters,
a single line, and not only whitespace.

Standard library only. No network access, no secrets, no input files.
"""

import hashlib
import os
import sys

ENTRY_LINE = (
    "Sir, this ice is hand-chipped from the very glacier you live on "
    "\u2014 I am simply returning it, at a price that respects your taste."
)

OUTPUT_PATH = "/output/entry.txt"


def digest(raw: bytes) -> str:
    """Return the sha256 hex digest of raw bytes."""
    return hashlib.sha256(raw).hexdigest()


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if len(line) < 1 or len(line) > 199:
        raise ValueError(
            f"entry line must be 1-199 characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    # Reject control characters (other than the line breaks already
    # excluded above): the gate reads plain UTF-8 text, so a stray
    # control character would be a surprise to the judge.
    bad = [ch for ch in line if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if bad:
        raise ValueError(
            f"entry line contains control characters: {[hex(ord(c)) for c in bad]}"
        )
    # UTF-8 round-trip: the gate reads the file as UTF-8 text.
    line.encode("utf-8").decode("utf-8")


def verify_written(path: str, expected: str) -> str:
    """Read the written file back and return its sha256 hex digest."""
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    if text.rstrip("\n") != expected:
        raise ValueError("written entry does not match the expected line")
    return digest(raw)


def main() -> int:
    validate(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # One trailing newline: the gate counts characters of the text, and a
    # single trailing newline keeps the file a clean one-line text file.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    digest = verify_written(OUTPUT_PATH, ENTRY_LINE)
    size = os.path.getsize(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({size} bytes, {len(ENTRY_LINE)} chars)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
