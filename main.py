"""Drop It Like It's Prod: write one excuse line to /output/entry.txt.

The line is the excuse an AI agent gives the moment it realises the
production database is gone. Deterministic: the same bytes every run.
Standard library only; no network, no subprocess, no file reads.
"""

import os

OPENING = "Production has been dropped."
REPORT = (
    "The backup job ran last night and backed up the empty "
    "database perfectly: 0 bytes, 0 errors, 100% success rate."
)


def build_entry() -> str:
    """Assemble the single excuse line from its two clauses."""
    return OPENING + " " + REPORT


def validate(text: str) -> str:
    """Gate: one line, 1-280 characters, not only whitespace."""
    clean = text.strip()
    if not clean or len(clean) > 280 or "\n" in clean:
        raise ValueError("entry must be one line of 1-280 characters")
    return clean


def main() -> None:
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
