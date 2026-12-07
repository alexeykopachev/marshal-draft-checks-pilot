import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description="Print the first N lines of a text file.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--limit", type=int, required=True)
    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        reason = str(exc) or type(exc).__name__
        message = f"count_lines: cannot read {args.input}: {reason}"
        message = (
            message.replace("\\", "\\\\")
            .replace("\r", "\\r")
            .replace("\n", "\\n")
            .replace("\x0b", "\\x0b")
            .replace("\x0c", "\\x0c")
            .replace("\x85", "\\x85")
            .replace(" ", "\\u2028")
            .replace(" ", "\\u2029")
        )
        sys.stderr.write(message + "\n")
        return 2

    lines = text.splitlines(keepends=True)
    sys.stdout.write("".join(lines[:args.limit]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
