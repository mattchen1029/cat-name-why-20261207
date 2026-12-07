"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text -- a fictional cat's name and the
real reason behind it -- to /output/entry.txt.

The gate allows UTF-8 text of 1 to 280 characters, not only whitespace,
so the line is kept short, specific and honest: one cat, one image,
one punch.
"""

import os
import sys

# A fictional cat. No real person, pet or personal detail is involved.
LINE = (
    "Noodle -- the night we brought him home, he flopped across the back "
    "of the sofa like a wet noodle and slid straight off, so Noodle stuck."
)

MAX_CHARS = 280


def valid_line(line: str) -> bool:
    """One non-blank line, 1-280 characters, no line breaks."""
    return bool(line) and len(line) <= MAX_CHARS and "\n" not in line \
        and "\r" not in line


def resolve_out_dir() -> str:
    """Prefer the grader's /output; OUTPUT_DIR only overrides for tests."""
    if os.environ.get("OUTPUT_DIR"):
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> int:
    line = LINE.strip()
    if not valid_line(line):
        print("entry line fails the gate: must be 1-280 chars, one line",
              file=sys.stderr)
        return 1

    out_dir = resolve_out_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except OSError:
        # Fall back to a local output folder if /output is not writable.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(line)

    # Round-trip check: what landed on disk must be exactly the line,
    # still inside the gate, or the run has failed.
    with open(out_path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line or not valid_line(written):
        print("round-trip check failed: entry.txt does not match the line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
