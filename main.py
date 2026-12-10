#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt — a single moment, one lesson,
and something for the future self to hold on to. The letter is fixed text:
the entry is the writing itself, so the program's job is to reproduce it
exactly, within the gate's 1-500 character cap (the letter is 490 characters,
492 UTF-8 bytes, verified by running main.py and measuring /output/entry.txt).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold half your SOL at 2 a.m. because the chart "
    "scared you, then watched it double by spring while you called it a "
    "cheap lesson? The lesson was not the money. It was that fear makes you "
    "sell your own conviction at a discount. Now you write the reason down "
    "before you buy, and you never touch it after midnight. If you are "
    "reading this with your finger over the sell button again, close the "
    "app, sleep, and let morning-you decide.\n"
    "\n"
    "\u2014 Me, still learning"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
