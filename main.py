#!/usr/bin/env python3
"""Check the one-line comb pitch (Python 3.13 stdlib only)."""

from pathlib import Path


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    line = text.strip("\n")
    assert "\n" not in line, "entry must be one line"
    n = len(line)
    assert 1 <= n <= 200, n
    assert n <= 120, n
    assert line.strip(), "whitespace-only"
    print(n)
    print(line)


if __name__ == "__main__":
    main()
