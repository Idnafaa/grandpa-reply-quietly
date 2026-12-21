#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Grandpa has discovered the big-letter button.

The comedy is in the typing itself: every word arrives in capitals,
signed off like a posted letter, while the sender sincerely believes
larger letters make him easier to hear. Then, still shouting, he asks
for a quiet reply because Grandma is napping — the contradiction is
the second laugh, and the nap is the warmth underneath it.
"""

import os
import sys

MAX_CHARS = 200

MESSAGE = (
    "HELLO THIS IS GRANDPA. I FOUND THE BUTTON THAT MAKES THE "
    "LETTERS BIG SO NOW YOU CAN HEAR ME BETTER. REPLY QUIETLY, "
    "GRANDMA IS NAPPING. - GRANDPA"
)

# Beats that must survive any future edit of the line.
REQUIRED_BEATS = ("HELLO THIS IS GRANDPA", "HEAR ME BETTER", "NAPPING")


def validate(text):
    """Check the one-liner against this bounty's gate."""
    problems = []
    if not text.strip():
        problems.append("message is blank")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters exceeds {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("message must be a single line")
    for beat in REQUIRED_BEATS:
        if beat not in text:
            problems.append(f"missing beat: {beat}")
    if text != text.upper():
        problems.append("grandpa types in capitals; keep it loud")
    return problems


def destination():
    """Pick the output directory the grader provides, else /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return value
    return "/output"


def run():
    problems = validate(MESSAGE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(MESSAGE + "\n")
    print(f"entry.txt written: {len(MESSAGE)}/{MAX_CHARS} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
