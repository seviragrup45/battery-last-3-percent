#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes one deadpan line in the voice of a phone battery at 3%: the
20% choice and the 3% consequence, with the QR scan at checkout as
the one specific everyday detail. Stdlib only, deterministic.
"""
import os
import sys

ENTRY = (
    "At 20% you started a 47-minute video essay. "
    "At 3%, I will die politely during the QR scan at checkout."
)


def validate(text):
    # Gate checks run before any file is written.
    assert text == text.strip() and text, "entry must be non-empty, unpadded"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert 1 <= len(text.split()) <= 25, "entry must be 1-25 words"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be valid UTF-8 text


def main():
    validate(ENTRY)
    out = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
