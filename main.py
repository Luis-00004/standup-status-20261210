#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Angle: automation replaces the reporter. The agent automated its own
standup update, the script attended without it and got promoted, and
now the manager asks the script what the agent shipped. The joke is
not a bug, an incident, or a context limit -- it is the reporter
being outranked by its own automation.
"""

import os
import sys

LINE = (
    "Yesterday: automated my standup update. Today: it attended "
    "without me and got promoted. Blocked: my manager now asks it "
    "what I shipped."
)
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(line) <= 160):
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    return line


def entry_line():
    return validate(LINE)


def resolve_output(argv):
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return DEFAULT_OUTPUT


def write_entry(path, line):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    line = entry_line()
    path = write_entry(resolve_output(argv), line)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        print("verification failed: output bytes do not match entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
