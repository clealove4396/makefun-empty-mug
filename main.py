"""Empty Mug, 3 PM: The Refill Text.

The ENTRY constant below is the submitted text verbatim: one text message
from an empty coffee mug to its owner at 3 PM. It must stay on one line
and under 159 characters. Running this module validates ENTRY and writes
it, UTF-8 encoded, to the output entry file. Deterministic, no network.
"""
import os

ENTRY = (
    "u up? it's 3pm. ur mug — empty since standup, cold since lunch, "
    "now holding pens and grudges. refill me or i unionize with the "
    "stapler and cc HR."
)


def validate_entry(entry):
    """Return entry unchanged if it is one non-empty line under 159 chars."""
    if not entry:
        raise ValueError("ENTRY must be non-empty")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if len(entry) >= 159:
        raise ValueError(f"ENTRY is {len(entry)} chars; limit is under 159")
    return entry


def main():
    validate_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        print("note: /output unavailable, falling back to ./output/entry.txt")
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
