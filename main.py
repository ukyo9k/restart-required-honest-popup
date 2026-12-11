#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Install Updates' popup line.

Final line: the OS admits it deliberately waited for the worst possible
moment - 40 unsaved tabs open, a report due in 9 minutes, three hours of
unsaved work - and then signs off with a cheerful "You're welcome."
"""
import os

# Competition gate (RULES.txt): entry must be 1-199 chars, UTF-8,
# not only whitespace. Fail loudly instead of silently writing a bad entry.
MAX_CHARS = 199

LINE = (
    "Restart required to install updates. We waited until you had 40 "
    "unsaved tabs open, a report due in 9 minutes, and 3 hours of "
    "unsaved work. You're welcome."
)


def validate(line: str) -> None:
    """Reject any line that would fail the competition gate."""
    if not line or line.strip() == "":
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS}-char gate"
        )


def main() -> None:
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    # Read back and compare bytes: never report success on a bad write.
    written = open("/output/entry.txt", "rb").read()
    if written != payload:
        raise RuntimeError(
            f"verification failed: wrote {len(payload)} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    main()
