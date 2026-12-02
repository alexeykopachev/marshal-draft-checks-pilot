import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description="Print the first N lines of a text file.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--limit", type=int, required=True)
    args = parser.parse_args()

    lines = args.input.read_text(encoding="utf-8").splitlines(keepends=True)
    sys.stdout.write("".join(lines[:args.limit]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
