"""Umbrella Excuse — make.fun entry.

Writes the one-line excuse an umbrella gave for vanishing in the
rain to /output/entry.txt.
"""
import os

ENTRY = (
    "My umbrella didn't vanish; it saw the rain, filed for divorce, "
    "and left with the wind as its new partner."
)


def main() -> None:
    # Judge gate: one line, kept well under the character cap.
    # Personification first, divorce punchline second.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
