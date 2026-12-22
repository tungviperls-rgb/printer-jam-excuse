"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the single-line entry to /output/entry.txt and verifies it fits
the bounty gate (one line, max 160 characters) with a safety margin.
"""

import os

ENTRY = (
    "I ate page 47 of your thesis at 2:58 a.m. because you named the file "
    "FINAL_final2 and I refuse to be an accomplice."
)

MAX_CHARS = 155
MAX_BYTES = 155
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert not (ENTRY.startswith('"') and ENTRY.endswith('"')), (
        "entry must not be wrapped in quotation marks"
    )
    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert char_count <= MAX_CHARS, f"entry too long: {char_count} chars"
    assert byte_count <= MAX_BYTES, f"entry too long: {byte_count} bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Round-trip check: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"

    print(ENTRY)
    print(
        f"chars={char_count} bytes={byte_count} "
        f"gate_margin={160 - max(char_count, byte_count)}"
    )


if __name__ == "__main__":
    main()
