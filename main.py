#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Install Updates' popup line.

Final line: the OS admits it deliberately waited for the worst possible
moment - 40 unsaved tabs open, a report due in 9 minutes, three hours of
unsaved work - and then signs off with a cheerful "You're welcome."
"""
import os

LINE = (
    "Restart required to install updates. We waited until you had 40 "
    "unsaved tabs open, a report due in 9 minutes, and 3 hours of "
    "unsaved work. You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
