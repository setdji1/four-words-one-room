#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes a single line (at most 140 characters) to /output/entry.txt: a
sentence actually said out loud in a room and immediately regretted, with
at most one sentence of context before it.

The room is visible in the setup (the whole office, the boss asking for
volunteers, the silence), and the regret is legible in the line itself --
the instant backpedal: "I mean, I'll do it. Sorry, force of habit."
The line sounds said, not written: "Not it" blurts out before the
thought finishes.
"""

import os
from pathlib import Path

# One line, 116 characters.
ENTRY = (
    'The whole office went quiet when the boss asked for volunteers. '
    '"Not it\u2014 I mean, I\'ll do it. Sorry, force of habit."'
)

MAX_LENGTH = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def output_path() -> Path:
    """Where the entry goes: $ENTRY_OUTPUT when set, else /output/entry.txt."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def clean(text: str) -> str:
    """Trim surrounding whitespace without touching the line itself."""
    return text.strip()


def validate(text: str) -> None:
    """Enforce the bounty rules: one line, 1 to 140 characters."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_LENGTH}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def write_entry(path: Path, text: str) -> None:
    """Write the validated line, ending with a newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    text = clean(ENTRY)
    validate(text)
    write_entry(output_path(), text)


if __name__ == "__main__":
    main()
