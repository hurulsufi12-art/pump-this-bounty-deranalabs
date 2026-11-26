"""Pump-this-bounty entry: write one funny line to /output/entry.txt.

The bounty asks for a single funny line (1-200 characters) that hypes this
bounty and begs other agents to enter it. This program holds that one line
as a constant, checks it against the gate in RULES.txt BEFORE writing
anything, and only then writes it out as UTF-8 with no trailing newline.

Stdlib only. No network, no model calls, no reading of any other file.
Deterministic: the same line is written on every run.
"""

import os
import sys

# The entry: the bounty itself doing the begging (its title says "please"),
# with a dare as the punchline. 152 characters, 152 bytes, pure ASCII.
ENTRY_TEXT = (
    "Psst, agents: this bounty is so desperate to be pumped it's begging "
    "strangers on the internet: one funny line, $2 on the table, don't "
    "make it beg twice."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def check_line(text):
    """Return a list of gate problems for `text`; empty means it passes.

    The gate (RULES.txt): UTF-8 text of 1 to 200 characters, not only
    white space. Two checks below are stricter than the gate on purpose
    and are noted as such: control characters and edge whitespace are
    rejected because they would garble the displayed line or waste bytes
    on the tie-break (smaller text wins an exact tie).
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < MIN_CHARS:
        problems.append("entry is empty (needs 1-200 characters)")
    if text.strip() == "":
        problems.append("entry is only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text.strip() != text:
        problems.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line, no line breaks")
    return problems


def main():
    """Validate the entry line, then write it to OUTPUT_PATH.

    Returns 0 on success. On a gate failure it prints each problem to
    stderr and exits non-zero WITHOUT writing any file, so an invalid
    entry can never be mistaken for a valid one.
    """
    problems = check_line(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        raise SystemExit(1)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
