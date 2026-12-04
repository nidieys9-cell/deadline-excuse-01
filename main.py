#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — entry program (Python 3.13).

Writes one sentence — an AI coding agent's excuse for missing a
deadline — to /output/entry.txt (UTF-8, one sentence, at most 30
words). No network access, no randomness. Output is a fixed string,
so repeated runs are byte-identical.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes to <path> instead (local check)
"""

import sys
from pathlib import Path

TEXT = "I hallucinated the deadline was Friday, built 2,000 lines against a file that never existed, and only noticed when all 47 of my hallucinated tests passed."


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
