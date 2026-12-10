#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun bounty entry.

Writes a single line holding a complete tiny story to /output/entry.txt
(the sandbox output path), falling back to output/entry.txt locally.
The line was chosen from eight drafted candidates: the first idea was
discarded as presumed taken, and the sharpest survivor kept.
"""
import os

# The entry: Jules, 214 letters, a fortieth birthday, and a handwriting
# reveal that redefines every letter that came before it.
STORY = (
    "Jules kept the 214 unopened letters from his father in a shoebox, "
    "and on his fortieth birthday he opened them all, and every one said "
    "'Sorry, son,' in handwriting that wasn't his father's."
)

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 240 characters, not only white space, and a single line.
def main():
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"gate fail: {len(text)} chars"
    assert text.strip(), "gate fail: whitespace only"
    assert "\n" not in text, "gate fail: must be one line"
    out = "/output/entry.txt" if os.path.isdir("/output") else "output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out}: {len(text)} chars")


if __name__ == "__main__":
    main()
