"""Write the last-cookie excuse as a single validated line."""

import os
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie for peace: "
    "one left isn't dessert, it's a family feud with sprinkles."
)
MAX_LENGTH = 120


def validate_entry(entry: str) -> str:
    """Return the entry unchanged after checking the one-line rules."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters")
    return entry


def output_path() -> Path:
    """Resolve the output file from the environment, with a fixed fallback."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Validate the excuse and write it with one trailing newline."""
    entry = validate_entry(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
