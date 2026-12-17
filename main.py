"""Write Grandma's funniest one-line text to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Honey, I accidentally liked your ex's photo from 2019. "
    "I have decided to stand by it."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 120:
        raise ValueError("Entry must be between 1 and 120 characters.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
