#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

A dependency-free program that writes the entry text to
/output/entry.txt, after checking it against the competition gate:
UTF-8 text, exactly one word, 1 to 280 characters, not only whitespace.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")

# Gate: entry text must be exactly one word of 1 to LIMIT characters.
LIMIT = 280

ENTRY_TEXT = "defenestration"


def valid(text, limit):
    return (
        bool(text.strip())
        and 1 <= len(text) <= limit
        and len(text.split()) == 1
    )


def main():
    if not valid(ENTRY_TEXT, LIMIT):
        raise SystemExit("entry text fails the gate")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    OUT_PATH.write_bytes(data)
    if OUT_PATH.read_bytes() != data:
        raise SystemExit("written bytes differ from entry text")
    print(f"wrote {OUT_PATH}: {len(ENTRY_TEXT)} chars")


if __name__ == "__main__":
    main()
