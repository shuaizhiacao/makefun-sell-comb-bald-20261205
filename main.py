#!/usr/bin/env python3
"""Write the one-line comb pitch to /output/entry.txt (Python 3.13 stdlib)."""

from pathlib import Path

PITCH = "This comb needs no hair — only the swagger of owning the tool."
OUT = Path("/output/entry.txt")


def main() -> None:
    line = PITCH.strip("\n")
    assert "\n" not in line, "entry must be one line"
    n = len(line)
    assert 1 <= n <= 200, n
    assert n <= 120, n
    assert line.strip(), "whitespace-only"
    OUT.write_text(line + "\n", encoding="utf-8")
    print(n)
    print(line)


if __name__ == "__main__":
    main()
