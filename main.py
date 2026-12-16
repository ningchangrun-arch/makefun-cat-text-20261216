#!/usr/bin/env python3
"""Write one 3 A.M. text message from a cat with very urgent business."""

import os
from pathlib import Path


MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def build_line() -> str:
    """Assemble the text from its increasingly unreasonable demands."""
    timestamp = "3:07 a.m. update:"
    grievances = [
        "bowl is 4% empty",
        "your foot moved under the blanket like prey",
        "I've screamed at the hallway ghost",
    ]
    # The threat escalates from snack logistics to interior-design violence.
    ultimatum = "open the tuna or the vase learns to fly"
    report = ", ".join(grievances[:2])
    report = f"{report}, and {grievances[2]}"
    return f"{timestamp} {report}. {ultimatum}."


def validate(line: str) -> None:
    """Reject anything that is not exactly one short, printable line."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if not line.isprintable():
        raise ValueError("entry must contain printable characters only")


def main() -> None:
    line = build_line()
    validate(line)
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
