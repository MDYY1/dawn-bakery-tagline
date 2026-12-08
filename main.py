#!/usr/bin/env python3
"""Dawn Bakery Tagline Sprint: tagline to /output/entry.txt."""
from pathlib import Path

TAGLINE = "The only thing up before you is the bread."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()