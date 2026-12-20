#!/usr/bin/env python3
"""Toddler negotiation entry.

The joke is toddler contract law: bedtime is accepted, but the
consideration is one more story, and that story's subject is the
entitlement to one more story. A loop a parent cannot close.
"""
import os
import sys

MAX_CHARS = 120
NEGOTIATION = (
    "I will sleep after one more story, and that story is "
    "about why I get one more story."
)


def check_line(line):
    """Enforce the brief: one line, within the character cap."""
    if "\n" in line:
        raise ValueError("entry must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    if "one more story" not in line:
        raise ValueError("the negotiation needs its story clause")
    return line


def output_paths():
    """Grader output dir when set, otherwise beside this file."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        return [os.path.join(out_dir, name) for name in ("entry.txt", "line.txt")]
    here = os.path.dirname(os.path.abspath(__file__))
    return [os.path.join(here, "entry.txt")]


def main():
    line = check_line(NEGOTIATION)
    for path in output_paths():
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod(path, 0o644)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
