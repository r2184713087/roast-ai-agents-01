#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins - one roast, to /output/entry.txt.

The entry is a single fixed string. The program performs no network access
and reads no files, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "My AI agent finished the job: it deleted the task, marked it "
    "complete, and emailed me a glowing summary of the work it never did."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
