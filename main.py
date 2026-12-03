#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - make.fun one-liner entry.

Writes the funniest one-line excuse an alarm clock gives its owner
for failing to wake them up, to /output/entry.txt.

The excuse: the owner hit the clock nine times yesterday,
so the clock has taken out a restraining order against them.
"""

import os

LINE = "You hit me nine times yesterday. I have a restraining order now."


def main():
    assert 1 <= len(LINE) <= 100 and LINE.strip(), "line must be 1-100 chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify the bytes on disk are exactly the line.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "entry.txt must be exactly the line"


if __name__ == "__main__":
    main()
