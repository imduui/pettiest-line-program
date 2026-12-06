#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt.

The line is validated before it is written: it must be a single line of
1 to 140 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "My password manager forgot my master password, then offered to "
    "email the reset link to the inbox it had locked me out of."
)


def validate(line):
    if not line.strip():
        return "entry line is empty or only whitespace"
    if "\n" in line or "\r" in line:
        return "entry line must be a single line"
    if len(line) > 140:
        return "entry line is %d characters, over the 140 limit" % len(line)
    if len(line) < 1:
        return "entry line is too short"
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print("error: %s" % error, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
