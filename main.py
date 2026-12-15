#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

Drafts set aside while choosing:
  - A generic compliment about looking gorgeous: warm, but anyone
    could have written it, and the mirror already says it for free.
  - A joke about toothpaste on a chin: bathroom-specific, yet it
    teases the reader before it cheers them up.
  - A pep talk about surviving yesterday: kind, but it could be
    stuck on a fridge, a laptop, or anywhere else in the house.

The winner had to belong in a bathroom, sound like one particular
person, and land before the reader has finished waking up. In a
shared house, hot water and the good towel are real currency, so
giving both up is a small, believable act of love. Calling that a
love letter was sweet but soft; the sharper ending admits romance
has survived shared bathrooms by getting a little damp, which is
the laugh, while the sacrifice before it keeps the warmth.
"""

import os

NOTE = (
    "Morning, love \u2014 saved you the hot water and the good towel. "
    "Romance isn't dead, it's just a bit damp."
)


def output_path():
    """Return where entry.txt belongs, honouring a local override."""
    directory = os.environ.get("MAKEFUN_OUTPUT", "/output")
    return os.path.join(directory, "entry.txt")


def check(note):
    """Fail loudly rather than write a note the gate would refuse."""
    if "\n" in note or not note.strip():
        raise ValueError("the note must be one non-empty line")
    if not 1 <= len(note) <= 140:
        raise ValueError(f"the note must be 1-140 characters, got {len(note)}")


def main():
    check(NOTE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
