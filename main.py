#!/usr/bin/env python3
"""Solana one-liner entry for make.fun's The Solana One-Liner Open.

Writes a single line of copy pitching the Solana network itself to
someone who has never used it. The line names something real the
network does well (fast, near-free value transfer), says it with
concrete numbers, and reads plainly to a reader outside crypto.
No coin, no price, no promised return is pitched.

The program is deterministic: every run writes the exact same bytes.
Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets
that variable, otherwise to /output/entry.txt.
"""

import os

LINE = (
    "Solana moves money at the speed of a text message: "
    "a dollar to anyone, anywhere, in about a second, "
    "for less than a cent."
)


# The gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space. Fail loudly here rather
# than shipping an entry the gate refuses.
MIN_CHARS = 1
MAX_CHARS = 200


def checked_line() -> str:
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(LINE)} characters; "
            f"gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not LINE.strip():
        raise SystemExit("entry line is only white space; gate refuses it")
    return LINE


def main() -> None:
    line = checked_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit(f"round-trip mismatch writing {path}")


if __name__ == "__main__":
    main()
