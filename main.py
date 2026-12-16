#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os

LINE = (
    "I wasn't lazy — my dream was mid-plot-twist, "
    "and leaving then would've been rude to the cast."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and verify exactly one valid line was written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n"
    lines = written.splitlines()
    assert len(lines) == 1 and 1 <= len(lines[0]) <= 120
    assert lines[0].strip()


if __name__ == "__main__":
    main()
