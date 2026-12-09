#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

One line, in the cat's own voice, reviewing the human's life choices:
the hours, the treats, the money, and the verdict.
"""

import os

ENTRY = (
    # One line, at most 199 characters: the cat's verdict on the human.
    "Up at 11:47. 2 of 9 treats. "
    '"Budget," he says, then buys a $214 chair for me. '
    "Verdict: fired. Keep the chair, lose the human."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
