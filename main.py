#!/usr/bin/env python3
"""Write one funny sentence: a houseplant's excuse for dying on vacation."""

from pathlib import Path

ENTRY = (
    "I held on until day five, when I saw your fridge photo of you "
    "hydrating daily with a tiny umbrella in your drink, and I quietly "
    "stopped participating."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    written = OUTPUT_PATH.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written file does not match ENTRY byte-for-byte")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"bytes: {len(written)}")
    print(f"written to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
