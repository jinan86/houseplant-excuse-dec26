"""Write the houseplant's one-sentence excuse to /output/entry.txt.

The entry is validated after writing so a truncated or altered file
fails loudly instead of being submitted silently.
"""

import re
from pathlib import Path

ENTRY = "I held on until day five, when I saw your fridge photo of you hydrating daily with a tiny umbrella in your drink, and I quietly stopped participating."
OUTPUT_PATH = Path("/output/entry.txt")


URL_PATTERN = re.compile(r"https?://|www\.", re.IGNORECASE)


def validate(entry: str) -> None:
    """Check length, single-line shape, no links, and on-disk bytes."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if URL_PATTERN.search(entry):
        raise ValueError("entry must not contain a link or URL")
    if OUTPUT_PATH.read_bytes() != entry.encode("utf-8"):
        raise ValueError("written file does not match ENTRY byte-for-byte")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    print(f"entry: {len(ENTRY)} characters, {len(data)} bytes")
    print(f"written to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
