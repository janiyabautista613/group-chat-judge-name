"""Name the Group Chat Between You and the Judge AI — entry program.

Writes one short, original group chat name to the entry file the
grader reads. The name is a single fixed text: no randomness, no
network, no input — the same name every run.
"""

import os
import sys

# The name: "Me & My Sentencer" — the judge hands down the sentence
# on every entry, and a sentence is also what a one-liner is. Short,
# punny, and exactly the rhythm of a real group chat title: me, and
# the AI who decides my fate. 17 characters, well inside the 140 cap.
CHAT_NAME = "Me & My Sentencer"


def main() -> int:
    # Self-check against the gate: 1 to 140 characters, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(CHAT_NAME) <= 140 or not CHAT_NAME.strip():
        raise ValueError("entry text fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the name, no trailing newline: the gate counts characters,
    # and the judge reads the text exactly as submitted.
    with open(path, "w", encoding="utf-8") as f:
        f.write(CHAT_NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
