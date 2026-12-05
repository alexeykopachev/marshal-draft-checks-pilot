import argparse
from pathlib import Path
import sys


def non_negative_int(value):
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid int value: {value!r}")
    if number < 0:
        raise argparse.ArgumentTypeError("must be a non-negative integer")
    return number


def main():
    parser = argparse.ArgumentParser(description="Print the first N lines of a text file.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--limit", type=non_negative_int, required=True)
    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"input file not found: {args.input}")
    lines = text.splitlines(keepends=True)
    sys.stdout.write("".join(lines[:args.limit]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
