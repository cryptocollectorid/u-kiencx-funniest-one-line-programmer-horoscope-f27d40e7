#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun bounty entry.

Writes one horoscope line (max 159 characters) to /output/entry.txt.
"""

import os

LINE = (
    "The stars say your Friday deploy will pass every check, then fail in "
    "production over a typo in the one config file you swore you never touched."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
