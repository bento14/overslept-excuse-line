#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With (make.fun entry, v2).

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program checks the line
against the competition's own gate (UTF-8 text of 1 to 120
characters, not only whitespace) and exits loudly instead of
shipping a line that would fail.

The v1 sleepwalking-phone line collapsed in round 2, so v2 changes
angle entirely: the alarm's own label gives the sleeper his motive.
A 6 a.m. alarm labeled 'Gym' is not an alarm at all, it is spam,
and spam gets reported, not obeyed. Motive, verdict, back to sleep.
"""

import os
import sys

MAX_CHARS = 120

# The line in three beats: the mislabeled alarm, the spam verdict,
# and the consequence. Kept as parts so each beat reads on its own.
SETUP = "My 6 a.m. alarm was labeled 'Gym,'"
VERDICT = "so I reported it as spam"
PUNCH = "and went back to sleep."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (SETUP, VERDICT, PUNCH)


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
