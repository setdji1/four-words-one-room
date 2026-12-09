#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line, 140 characters or fewer, to /output/entry.txt: a sentence
actually said out loud in a room and immediately regretted, with at most
one sentence of context before it.
"""
import os
from pathlib import Path

# One line, 116 characters. The room is visible (the whole office, the boss
# asking for volunteers, the silence), the regret is legible in the line
# itself (the instant backpedal: "I mean, I'll do it. Sorry, force of
# habit."), and it sounds said, not written -- "Not it" blurts out before
# the thought finishes.
ENTRY = (
    'The whole office went quiet when the boss asked for volunteers. '
    '"Not it\u2014 I mean, I\'ll do it. Sorry, force of habit."'
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range"
    assert text.count("\n") == 0, "must be a single line"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
