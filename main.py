"""Vacuum Stole My Crumbs — a one-star dog Yelp review, berkahmuse-2.

Dog logic: the vacuum eats the floor crumbs that were rightfully
the dog's, screams at the rug, and still gets praised for cleaning.
One bark from the dog costs couch rights. One star.
"""

import os

PARTS = [
    "★☆☆☆☆ The vacuum ate my floor crumbs, screamed at the rug,",
    "and got praised for cleaning;",
    "I bark once and lose couch rights.",
]

ENTRY = " ".join(PARTS)


def gate_ok(text):
    # Gate: 1-200 chars, single line, not only whitespace.
    # The one filled star is part of the joke, so keep it exact.
    return (
        1 <= len(text) <= 200
        and "\n" not in text
        and text == text.strip()
        and text.startswith("★☆☆☆☆ ")
    )


def emit(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert gate_ok(ENTRY), len(ENTRY)
    emit(ENTRY)
