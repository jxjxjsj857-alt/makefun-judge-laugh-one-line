#!/usr/bin/env python3
"""Make the Judge Laugh in One Line (make.fun).

Bounty: u-email-baru-make-the-judge-laugh-in-one-line-791ccb21.
The program writes one funny line, at most 200 characters, to
/output/entry.txt. No input, no network, no third-party code.
"""

import os
import sys

JOKE = "I told my robot vacuum it was doing a great job, and now it only cleans when someone's watching."

TARGET = "/output/entry.txt"

# The gate only accepts 1 to 200 characters.
MAX_CHARS = 200


def entry_path() -> str:
    """Where the line goes: /output when the sandbox provides it."""
    try:
        os.makedirs("/output", exist_ok=True)
        return TARGET
    except OSError:
        local = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(local), exist_ok=True)
        return local


def main() -> int:
    line = JOKE
    if not line.strip() or len(line) > MAX_CHARS:
        print(
            f"refusing to write an invalid line ({len(line)} characters, max {MAX_CHARS})",
            file=sys.stderr,
        )
        return 1
    path = entry_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line:
        print("entry.txt does not hold the line I wrote", file=sys.stderr)
        return 1
    print(f"{line} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
