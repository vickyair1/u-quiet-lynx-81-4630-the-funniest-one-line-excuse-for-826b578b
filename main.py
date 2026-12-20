"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (under 200 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I was stuck in a lift with a dead phone and a man named Colin, "
    "who made you a card from a parking receipt and has wished you well "
    "twice \u2014 two more times than me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
