#!/usr/bin/env python3
"""Writes the one-line performance review entry."""
import os

LINE = "Rated 'Exceeds Expectations' for pressing Retry on me 47 times instead of reading the error message once."


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
