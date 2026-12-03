#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single one-line warning label, the kind that should come printed
on the box of a human being, to /output/entry.txt.

The entry itself (125 characters, 19 words, one line):
  "WARNING: Contents will insist they are fine, argue with strangers
   online, and check the fridge twice knowing nothing changed."

Rules it must satisfy (from the competition kit):
  * one line of plain text, no formatting or notes
  * at most 25 words
  * 1 to 180 characters of UTF-8 text, not only whitespace

Validation raises ValueError on a bad label instead of using assert,
because asserts are stripped out when Python runs with -O and would
silently stop guarding the entry.
"""

import os

ENTRY = (
    "WARNING: Contents will insist they are fine, argue with strangers "
    "online, and check the fridge twice knowing nothing changed."
)

MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def validate_label(label: str) -> str:
    """Check one candidate label against every rule in the kit.

    Returns the label unchanged when it passes; raises ValueError
    describing the first failed rule otherwise.
    """
    if not isinstance(label, str):
        raise ValueError("entry must be text")
    if len(label) < MIN_CHARS:
        raise ValueError(f"entry is {len(label)} chars, under {MIN_CHARS}")
    if not label.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in label or "\r" in label:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in label):
        raise ValueError("entry must not contain control characters")
    if len(label) > MAX_CHARS:
        raise ValueError(f"entry is {len(label)} chars, over {MAX_CHARS}")
    words = label.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")
    try:
        label.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be UTF-8 text") from exc
    return label


def main() -> None:
    label = validate_label(ENTRY.strip())
    words = label.split()

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(label)
    print(f"Wrote {len(label)} chars, {len(words)} words to {out_path}")
    print(label)


if __name__ == "__main__":
    main()
