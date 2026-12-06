#!/usr/bin/env python3
"""The Friday Ship Lie-Off — write one lie to entry.txt.

Standard library only. The output directory is resolved in this order:
MAKEFUN_OUTPUT_DIR, then /output, then ./output.
"""

import os

# The gate: entry.txt must be 1-140 characters of valid UTF-8, one line.
MAX_LINE_CHARS = 140

ENTRY = "I'll deploy at 5 p.m. Friday; worst case, Monday-me fixes it, and honestly, Monday-me deserves it."

assert 1 <= len(ENTRY) <= MAX_LINE_CHARS, "entry line outside the 1-140 char gate"


def resolve_output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        # One trailing newline: still exactly one line, still within the gate.
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
