#!/usr/bin/env python3
"""One-line elevator excuse for the make.fun bounty.

Management deleted floor 13 from the panel and called it 14, so the
elevator stops in the lie between them. One line, 125 characters,
inside the 1-160 character gate, with no wrapping quotation marks.
Standard library only, deterministic output.
"""
import os

LINE = (
    "You deleted 13 from my panel and called it 14, so I stop in the "
    "lie between them \u2014 the only floor where nobody's rent is due."
)


def verify(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1-160 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if line.startswith('"') or line.startswith("'"):
        raise ValueError("line must not be wrapped in quotation marks")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")


def main():
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
