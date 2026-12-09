#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for a missed deadline.

The program writes a single sentence to /output/entry.txt. The line is
the excuse itself: the deadline was missed because the author was busy
writing the excuse, and the excuse turns out to be the best work of the
week. Specific, sayable out loud, and it lands on the first reading.
"""

import os

EXCUSE = (
    "I missed the deadline because I was busy writing this excuse, "
    "and honestly it's the best work I've done all week."
)


def main() -> None:
    # Self-check the gate before writing: one sentence, 1-140 chars.
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
