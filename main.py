# One-word entry: the single best word for "The Easiest Bounty in the World".
# main.py — make.fun entry for "The Easiest Bounty in the World"
# (competition slug: u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
#
# What this program does
# ----------------------
# It writes exactly one word to /output/entry.txt and nothing else.
# The competition is a program/v1 bounty: the grader runs this file,
# then a sealed gate scorer checks the artifact, and only a valid
# artifact goes before the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 280 characters (inclusive)
#   * it is not only whitespace
#   * the brief also requires the entry to be EXACTLY ONE WORD and
#     nothing else: no punctuation, no second word, no trailing
#     newline
#
# The word
# --------
# "defenestration" — the act of throwing someone or something out of
# a window. It is a real word, it lands in one breath, it is funny,
# strange and surprising, it needs no explanation to hit, and it is
# not the obvious first word anyone reaches for. One word, well chosen.
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The word lives in a single constant, ENTRY_LINE, so the text
#     the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk. An extra shape
#     check enforces "exactly one word": a single run of letters,
#     nothing else.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the word itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------

ENTRY_LINE = "defenestration"

MIN_CHARS = 1
MAX_CHARS = 280

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) < MIN_CHARS:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is exactly one word, nothing else
# ---------------------------------------------------------------------------


def check_single_word(text: str) -> None:
    if not text.isalpha():
        raise ValueError(
            "shape: entry text must be exactly one word (letters only, "
            "no punctuation, no spaces, no newline)"
        )
    if len(text.split()) != 1:
        raise ValueError("shape: entry text must be exactly one word")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_word(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the word.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
