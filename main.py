#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one line to /output/entry.txt (or $OUTPUT_PATH): the text a
houseplant sends its owner after a week without water.

The joke: the plant has spent the dry week doing the emotional maths
and reached the kindest available explanation -- not neglect, but
bereavement. It has already told the window (its only confidant, the
thing it faces all day) that the owner died, because believing that
hurt less than believing it was simply forgotten. Wounded dignity,
quiet guilt, and the week of neglect is the whole engine: only seven
unwatered days could make "you must be dead" the *comforting* theory.
"""

import os

# The line. Premise first (no water, a week), confession in the middle
# (told the window you died), punchline last (easier than forgotten).
LINE = (
    "No water for a week, so I told the window you died — "
    "it was easier than believing you just forgot me."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Mechanically enforce the brief before anything is written."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "must be a single line"
    # One sentence, one breath: a single terminal period, no earlier
    # sentence breaks splitting the text into two messages.
    assert line.endswith("."), "line must close with a full stop"
    assert line.count(".") == 1, "exactly one sentence"
    lowered = line.lower()
    # Premise beats: the week and the missing water must both be felt.
    assert "week" in lowered, "the week of neglect must be named"
    assert "no water" in lowered, "the missing water must be named"
    # The plant's voice: it speaks in first person to its owner.
    assert " i " in f" {lowered} ", "plant must speak as 'I'"
    assert "you" in lowered, "the owner must be addressed"
    # Punchline closing: the last clause is the sting, not setup.
    assert lowered.endswith("forgot me."), "must land on the punchline"
    # Structure order: premise (week) -> confession (told the window)
    # -> punchline (forgot me). The laugh must arrive last, so the
    # beats may never be reordered into explanation-after-joke.
    beats = [lowered.index("week"), lowered.index("told the window"),
             lowered.index("forgot me")]
    assert beats == sorted(beats), "beats out of order: premise, confession, punchline"
    # Tight phrasing, one breath: no double spaces, no padding words,
    # and short enough to arrive as a single text message.
    assert "  " not in line, "no double spaces"
    assert len(line.split()) <= 24, "too wordy for one text message"


def main() -> None:
    validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
