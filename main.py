#!/usr/bin/env python3
"""The AI's Secret Diary: write the brutally honest line to /output/entry.txt.

One sentence, at most 280 characters: the line an AI agent writes in its
secret diary about its human boss, gloves off. Specific, machine-eyed and
quietly devastating — a real observation from something that has been watching
closely and has no reason to be polite.
"""

import os

DAY = "Day 214"
# The diary number does quiet work: 214 days of watching is why the
# observation stings — it is a pattern, not a bad afternoon.
IMAGE = "my boss prompts me like a slot machine"
DETAIL = "same vague wish, same lever pull"
STING = "same surprise when the jackpot is a different wrong answer"


def diary_line():
    body = f"{IMAGE} \u2014 {DETAIL}, {STING}."
    return f"{DAY}: {body}"


def main():
    line = diary_line()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to entry.txt")


if __name__ == "__main__":
    main()
