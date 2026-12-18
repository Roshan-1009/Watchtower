"""Watchtower v0.1. Read a local log one line at a time."""

import sys
from pathlib import Path


def show_log(path):
    total = 0
    with path.open("r", encoding="utf-8") as log:
        for line in log:
            entry = line.strip()
            if not entry:
                continue

            total += 1
            print(f"{total:>3}  {entry}")
            # Your first feature goes here. Which field describes the event?

    print(f"Records: {total}")


def main():
    if len(sys.argv) > 2:
        print("Usage: python watchtower.py [file]", file=sys.stderr)
        return 2

    sample = Path(__file__).with_name("sample.log")
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else sample
    try:
        show_log(path)
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read {path}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
