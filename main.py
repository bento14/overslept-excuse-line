#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With (make.fun entry).

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program checks the line
against the competition's own gate (UTF-8 text of 1 to 120 characters,
not only whitespace) and exits loudly instead of shipping a line that
would fail.

The joke twists the classic advice — put your phone across the room so
you have to get up — by letting the sleeper sabotage it himself:
sleepwalking me fetches the phone, hits snooze, and tucks them both
back in. The concrete scene carries it, and the punch lands last.
"""

import os
import sys

MAX_CHARS = 120

# The line in three beats: the sensible setup, the self-sabotage,
# and the punch. Kept as parts so each beat can be read on its own.
SETUP = "I put my phone across the room"
SABOTAGE = "sleepwalking me fetched it, hit snooze"
PUNCH = "and tucked us both back in."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s; %s, %s" % (SETUP, SABOTAGE, PUNCH)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
