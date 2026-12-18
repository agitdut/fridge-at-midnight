#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt.

Falls back to ./output/entry.txt when /output is not writable
(e.g. running locally outside the grading sandbox).
"""

import os

LINE = (
    "At midnight I open the fridge and eat shredded cheese from the bag "
    "like a raccoon who pays rent."
)


def validate(line: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    # One sentence: a single terminal period, no internal sentence breaks.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must fit on one line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry() -> str:
    validate(LINE)
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    print(write_entry())
