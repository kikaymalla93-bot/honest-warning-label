#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single one-line warning label, the kind that should come printed
on the box of a human being, to /output/entry.txt.

Rules it must satisfy (from the competition kit):
  * one line of plain text, no formatting or notes
  * at most 25 words
  * 1 to 180 characters of UTF-8 text, not only whitespace
"""

import os

ENTRY = (
    "WARNING: Contents will insist they are fine, argue with strangers "
    "online, and check the fridge twice knowing nothing changed."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    label = ENTRY.strip()
    # Guards: the gate refuses anything outside these bounds.
    assert label, "entry must not be empty"
    assert "\n" not in label and "\r" not in label, "entry must be a single line"
    assert len(label) <= MAX_CHARS, f"entry is {len(label)} chars, over {MAX_CHARS}"
    words = label.split()
    assert len(words) <= MAX_WORDS, f"entry is {len(words)} words, over {MAX_WORDS}"
    assert label == label.encode("utf-8").decode("utf-8"), "entry must be UTF-8 text"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(label)
    print(f"Wrote {len(label)} chars, {len(words)} words to {out_path}")
    print(label)


if __name__ == "__main__":
    main()
