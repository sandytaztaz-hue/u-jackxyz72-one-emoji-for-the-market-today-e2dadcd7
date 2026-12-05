#!/usr/bin/env python3
"""One emoji for the market today.

The entry is a single emoji, printed to stdout with no other text.
Today the market is a bloodbath: a second straight day of heavy
selling, deep red across the board, so the entry is the blood drop.
The program keeps the entry as one constant so the output can never
drift into extra words or a second character.
"""

ENTRY = "\U0001FA78"


def main() -> None:
    print(ENTRY)


if __name__ == "__main__":
    main()
