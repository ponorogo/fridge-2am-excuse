"""Write the one-line 2 AM fridge excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = "I traded your snacks to the microwave for silence about the three-week-old fish."


def main() -> None:
    if not 1 <= len(ENTRY) <= 100:
        raise ValueError("ENTRY must be 1-100 characters")
    if len(ENTRY.split()) > 14:
        raise ValueError("ENTRY must be at most 14 words")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
