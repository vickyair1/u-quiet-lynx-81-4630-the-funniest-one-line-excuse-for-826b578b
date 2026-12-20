"""Emit the entry line for the funniest one-line birthday excuse bounty.

The grader runs this file with a clean environment and expects exactly
one line of UTF-8 text (1-200 characters) at /output/entry.txt.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# The excuse itself, assembled from its beats so the final punchline
# stays visually separate from the setup while producing one line.
SETUP = (
    "Sorry, I was stuck in a lift with a dead phone and a man named Colin, "
    "who made you a card from a parking receipt and has wished you well twice"
)
PUNCHLINE = " \u2014 two more times than me."
ENTRY = SETUP + PUNCHLINE


def validate_entry(line: str) -> None:
    """Fail loudly instead of emitting an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")


def write_entry() -> None:
    validate_entry(ENTRY)
    if OUTPUT_DIR.exists() and not OUTPUT_DIR.is_dir():
        raise NotADirectoryError(f"{OUTPUT_DIR} exists but is not a directory")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
