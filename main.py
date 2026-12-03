#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single-line text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt (or $MAKEFUN_OUTPUT).

The entry is a fixed, hand-written line. The program's job is to emit it
deterministically and to guard the competition's rules before writing:
  * 1 to 140 characters (UTF-8)
  * exactly one line (no newline characters inside the text)
  * at most 20 words
  * not only white space
"""

import os
import sys

# The entry: a dry, deadpan complaint. The plant has stopped begging and
# started rationing — its last green leaf treated like the final slice of
# pizza, with the neglectful owner pointedly uninvited.
ENTRY = (
    "Day seven. I'm rationing my last green leaf like it's the final "
    "slice of pizza and you're not invited."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> list[str]:
    """Check the entry against the competition's gate rules."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) < 1 or len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(
            f"entry is {len(words)} words, must be at most {MAX_WORDS}"
        )
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry,
    # byte for byte, so a partial or mangled write can never slip through.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        print("invalid entry: written file does not match ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
