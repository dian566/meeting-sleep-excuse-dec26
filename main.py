#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

A make.fun entry: the excuse blurted on waking in a work meeting.
The joke turns the meeting into the thing everyone wishes it had
been — an email — then twists the office cliché "per my last
email" into "per my last nap", and lands on the fear that the
dream-reply was spoken out loud in front of the whole room.
"""

import os

ENTRY = (
    "Sorry — I just dreamed this meeting was an email saying "
    "'per my last nap'; please tell me I didn't reply out loud."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the one-line excuse, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    The gate wants UTF-8 text of 1 to 160 characters, not only
    white space; the brief wants one line: the excuse given the
    moment someone wakes after dozing off in a work meeting,
    clean everyday humor with a real punchline.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    # Every beat of the joke must survive any future edit: the
    # apology on waking, the meeting-as-email dream, the twisted
    # office cliché, and the fear it was all said out loud.
    required = {
        "apology on waking": "Sorry — I just dreamed",
        "meeting wished into an email": "this meeting was an email",
        "twisted office cliché": "'per my last nap'",
        "punchline fear": "please tell me I didn't reply out loud.",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line, still
    # inside the 160-character gate after the round trip.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
