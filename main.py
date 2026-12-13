#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one funny line to /output/entry.txt: a deadpan,
specific, absurd excuse for being late.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I got stuck behind a goldfish funeral, "
    "and the tiny hearse stopped at every light."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
