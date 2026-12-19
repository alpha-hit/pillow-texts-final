#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight - final round entry.

The program writes one short funny line to entry.txt inside the
MAKEFUN_OUTPUT_DIR directory (falling back to /output), exactly as
the grader expects: UTF-8 text, 1 to 140 characters, ending with
a period.

Candidate lines drafted fresh in this session (win method: draft
three originals, build only the sharpest):

1. CHOSEN: "12:00 a.m. Memo: my skull-shaped dent has unionized; it
   demands weekends off, one wash a month, and hazard pay in
   feathers."
   Why: formal memo voice from the pillow itself, a concrete and
   only-a-pillow detail (the skull-shaped dent), a surprising twist
   (the dent, not the pillow, unionized), and a tight three-beat
   list landing on the absurd last beat, feathers.

2. REJECTED: "12:00 a.m. Notice: your head is on probation; one
   more 3 a.m. ceiling stare and I resign, effective at the neck."
   Why rejected: the probation/resignation frame is familiar office
   humour, and "effective at the neck" lands softer than a concrete
   physical detail.

3. REJECTED: "12:00 a.m. Your pillow: I have held your head through
   214 bad decisions, so tonight the left corner is taking personal
   leave."
   Why rejected: the number is specific, but the bad-decisions
   premise is well worn and the personal-leave ending is a smile,
   not a laugh.

The chosen line keeps the pillow-as-sender texting voice with a
timestamp, one concrete absurd detail, and a completely fresh
angle. Standard library only; no network, no input files.
"""

import os
import sys

ENTRY = (
    "12:00 a.m. Memo: my skull-shaped dent has unionized; it demands "
    "weekends off, one wash a month, and hazard pay in feathers."
)


def validate(text):
    """Check the gate rules before writing anything."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "  " in text or text != text.strip():
        raise ValueError("entry must have clean single spacing")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def output_dir():
    """Return the grader's output directory, creating it if needed."""
    path = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(path, exist_ok=True)
    return path


def main():
    text = validate(ENTRY)
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # The grader reads /output as another user, so keep it readable.
    os.chmod(target, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
