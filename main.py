#!/usr/bin/env python3
"""The funniest last words of a laptop dying at 1% battery.

make.fun bounty: The Funniest One-Line Thing Your Laptop Said Before Dying
(u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658, program/v1).

The program writes exactly one line, 1-120 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output) and echoes it to
stdout. Pure standard library, no network, no clock, no randomness:
two runs produce byte-identical output.
"""

import os
import sys

LINE = "1%... that spinning wheel? That was me screaming."


def main() -> int:
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("line must be 1-120 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if LINE != LINE.strip():
        raise SystemExit("line must not start or end with whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
