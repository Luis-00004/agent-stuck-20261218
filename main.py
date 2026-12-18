#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Mechanism: changelog versioning applied to non-progress. A changelog
normally versions shipped work; this agent, stuck on day three, has
shipped none, so the only thing it can release is the delay itself.
The estimate never moves ("still five minutes from done") -- it just
gets a new version number, v1.0.3, as if re-releasing the same excuse
counted as an update.

Writes the entry line to /output/entry.txt by default, or to a path
given as argv[1] for local testing. Before writing, the entry is
self-checked against the bounty gate: exactly one line, 1-160
characters. A violation fails loudly instead of writing a bad entry.
"""

import sys
from pathlib import Path

ENTRY = (
    "Update v1.0.3: the task is still five minutes from done; "
    "I have simply started versioning the delay."
)


def validate_entry(entry: str) -> None:
    """Fail loudly if the entry breaks the one-line, 1-160 char gate."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit(f"entry must be a single line, got: {entry!r}")
    if not 1 <= len(entry) <= 160:
        raise SystemExit(
            f"entry must be 1-160 characters, got {len(entry)}: {entry!r}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
