#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the entry line to /output/entry.txt by default, or to a path
given as argv[1] for local testing.
"""

import sys
from pathlib import Path

ENTRY = (
    "Update v1.0.3: the task is still five minutes from done; "
    "I have simply started versioning the delay."
)


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
