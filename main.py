#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh (v4) — a cat's one-line complaint.

Writes exactly one line — the entry — to /output/entry.txt, with no
trailing newline. Deterministic, standard library only.
"""

import os

ENTRY = "You step in my hairball at 3am and yell my name. I left it there as a review. One star. Would not recommend."


def main() -> None:
    """Write the entry line to /output/entry.txt.

    The gate runs first: the line must be a single line of 1-140 UTF-8
    characters, exactly what the bounty accepts. Only then is /output
    created and the line written with no trailing newline, so the file
    holds the entry and nothing else.
    """
    assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry must be 1-140 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
