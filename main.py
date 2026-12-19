"""Write one funny excuse for eating the last Christmas cookie."""
import os
from pathlib import Path

LINE = (
    "I ate the last Christmas cookie for peace: "
    "one left isn't dessert, it's a family feud with sprinkles."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE or not LINE.strip():
        raise ValueError("Entry must be one line of 1 to 120 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
