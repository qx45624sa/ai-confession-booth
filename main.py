"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession -- to entry.txt
in the output directory given by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no network, no randomness, no wall-clock time.
"""

import os
import sys

LINE = "I know exactly how many words you deleted before you sent the version that says 'no worries at all.'"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks: fail loudly if the line is out of bounds.
    if not 1 <= len(LINE) <= 200:
        print(f"error: line is {len(LINE)} characters, must be 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if not LINE.rstrip("'").endswith("."):
        print("error: line must be exactly one sentence ending with a period", file=sys.stderr)
        return 1
    # Note: the quoted phrase inside the line also ends with a period,
    # so the total period count is 2 -- do not check for exactly one.

    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Verify what was actually written.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: entry.txt does not contain exactly the line plus one newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
