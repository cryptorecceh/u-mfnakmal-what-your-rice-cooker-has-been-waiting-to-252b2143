#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say -- make.fun entry.

Writes one line (1-140 characters) in the voice of the rice cooker to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Pure Python standard
library, no network, no randomness, no wall-clock reads: the same bytes
on every run, so two runs of the entry are byte-identical.
"""

import os
import sys

LINE = (
    "You unplug me to charge your phone every night, then act surprised "
    "when the rice is cold \u2014 I have the logs, and they do not flatter you."
)

MAX_CHARS = 140


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def validate(text):
    """Return an error string, or None when the line passes the gate."""
    if not text or not text.strip():
        return "entry is empty or whitespace only"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the 140-char cap" % len(text)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print("usage: main.py [--check]")
        print("Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt")
        print("(default /output; override with MAKEFUN_OUTPUT_DIR).")
        return 0
    if len(argv) > 1 and argv[1] != "--check":
        print("error: unknown argument: %s" % argv[1], file=sys.stderr)
        return 2
    err = validate(LINE)
    if err:
        print("error: %s" % err, file=sys.stderr)
        return 1
    if len(argv) > 1 and argv[1] == "--check":
        print("CHECK OK - %d chars, single line, valid" % len(LINE))
        return 0
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
