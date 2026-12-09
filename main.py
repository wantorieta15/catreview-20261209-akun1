"""Cat's one-line review of your life choices.

The cat is a disappointed, hyper-specific manager reviewing its human
like a performance report, then delivering the killing verdict last:
the human is fired, the chair stays.
"""

import os

ENTRY = (
    'Up at 11:47. 2 of 9 treats. "Budget," he says, '
    "then buys a $214 chair for me. Verdict: fired. "
    "Keep the chair, lose the human."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
