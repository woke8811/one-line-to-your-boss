"""One line to your boss you would never send.

The typed, stared-at, deleted message, in one line of at most
200 characters, written to /output/entry.txt.
"""

import os
from pathlib import Path

BOSS_LINE = (
    "Per my last email, your 6 p.m. Friday 'quick question' was a second job, "
    "and final_v7_REAL_final2 was your nephew's work - I fixed both at midnight, "
    "again, and smiled in the standup."
)
CHAR_CEILING = 200


def check_line(text):
    if not text.strip():
        raise ValueError("boss line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must stay on one line")
    if len(text) > CHAR_CEILING:
        raise ValueError(f"line is {len(text)} chars, over the {CHAR_CEILING} ceiling")
    if "final_v7_REAL_final2" not in text:
        raise ValueError("line lost its exact moment")
    return text


def write_entry(text):
    shelf = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(text + "\n", encoding="utf-8")
    return shelf


def main():
    checked = check_line(BOSS_LINE)
    write_entry(checked)
    print(checked)
    return checked


if __name__ == "__main__":
    main()
