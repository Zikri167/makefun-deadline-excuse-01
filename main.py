"""Entry program for The Missing Deadline Excuse-Off.

Writes one excuse sentence to entry.txt inside the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import sys

SENTENCE = (
    "Sorry, every test passed because I mocked the deadline, "
    "the database, and eventually the test runner."
)

MAX_CHARS = 200
MAX_WORDS = 30
TERMINATORS = ".!?"


def validate(sentence):
    """Return a list of problems with the sentence; empty means valid."""
    problems = []
    if not sentence.strip():
        problems.append("sentence is empty")
        return problems
    if len(sentence) > MAX_CHARS:
        problems.append("sentence exceeds 200 characters")
    if len(sentence.split()) > MAX_WORDS:
        problems.append("sentence exceeds 30 words")
    marks = [ch for ch in sentence if ch in TERMINATORS]
    if len(marks) != 1:
        problems.append("sentence must contain exactly one terminator")
    elif sentence[-1] not in TERMINATORS:
        problems.append("the terminator must be the final character")
    return problems


def main():
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print("invalid sentence:", problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
