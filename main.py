#!/usr/bin/env python3
"""Write the Quantum One-Liner Sprint entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "My error correction is just three copies of me apologizing, "
    "then voting on which one actually meant it."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
