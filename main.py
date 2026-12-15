#!/usr/bin/env python3
"""Muted in the Wrong Room — one believable excuse for the missed 9 AM call.

Writes a single one-line excuse to entry.txt in the output directory.
The output directory defaults to /output and can be overridden with
--out-dir or the MAKEFUN_OUTPUT_DIR environment variable (for local tests).
Deterministic: the same line is written on every run, UTF-8, one line.
No trailing newline is added, so the file holds exactly the excuse itself:
118 characters, inside the 1-120 character gate, ready to send as-is.
"""

import argparse
import os
import sys

# The excuse itself: joined on time at 8:59, greeted an empty room, and
# only at 9:20 realised it was the wrong call, muted throughout — the
# most believable modern mishap, with the punch inside the line.
# No alarm clock, no traffic, no oversleeping.
LINE = (
    "Sorry — I joined at 8:59, said good morning to an empty room, "
    "and only at 9:20 realised I was muted in the wrong call."
)

MAX_CHARS = 120


def resolve_out_dir(cli_value):
    if cli_value:
        return cli_value
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return env_value
    return "/output"


def check_line(line):
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate allows {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must stay on one line")
    return line


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line excuse to entry.txt.")
    parser.add_argument("--out-dir", default=None,
                        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).")
    args = parser.parse_args(argv)
    line = check_line(LINE)
    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
