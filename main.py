#!/usr/bin/env python3
"""Release Notes From Real Life -- V2 entry writer.

Writes one brutally honest changelog line (at most 160 characters)
about the "just one more episode" habit to entry.txt under the
output directory the grader provides.

Angle: a version-bump note that treats binge-watching as a shipped
feature -- the count is logged precisely, and the punchline is that
the tomorrow it promises never ships.
"""

import os
import sys

LINE = (
    "v2.4.0: 'just one more episode' now correctly logs 4 episodes, "
    "3 hours, and a 2 a.m. promise to sleep early tomorrow. "
    "Tomorrow remains unreleased."
)


def validate(line):
    """The gate only accepts one line of 1-160 characters."""
    if not line or len(line) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
