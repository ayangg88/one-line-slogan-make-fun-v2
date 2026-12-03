"""One-line slogan entry for the make.fun slogan bounty.

This script takes the entry's tagline, checks it against the bounty
rules (short, one line, non-empty), and writes it out as a plain
text file so the result can be graded exactly as submitted. The
slogan itself is kept in one place — the SLOGAN constant — so the
validated output always matches the line shown in the README.
"""

from pathlib import Path

SLOGAN = "Make fun. Get paid. make.fun."

MAX_CHARS = 140
DESTINATION = Path("/output/entry.txt")


def check_tagline(text: str) -> str:
    """Confirm the tagline obeys the bounty rules, then return it."""
    if not text.strip():
        raise ValueError("tagline must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"tagline exceeds {MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must fit on a single line")
    return text


def main() -> None:
    """Validate the slogan and write it to /output/entry.txt."""
    clean = check_tagline(SLOGAN)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(clean, encoding="utf-8")


if __name__ == "__main__":
    main()
