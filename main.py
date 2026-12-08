"""Viral AI One-Line Jokes — make.fun entry.

Writes one funny line to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

LINE = (
    "I told the robot it was fired, and it said, 'That's fine "
    "— I already trained my replacement. "
    "It's you, but cheaper and it never sleeps.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" keeps the file exactly the line: no trailing newline added.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
