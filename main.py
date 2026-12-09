#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — entry program (pure stdlib).

Writes a single line, at most 199 characters: the review a cat would write
about its human's life choices, in the cat's own voice — the career, the
hours, the money and the relationships, all through feline judgment.

The line (165 characters):
    My human swapped sleep for a salary, love for a lease, and still
    believes the warm laptop is his. Verdict: loyal servant, dreadful life
    choices. I stay for the food.
"""

import os

LINE = (
    "My human swapped sleep for a salary, love for a lease, and still "
    "believes the warm laptop is his. Verdict: loyal servant, dreadful life "
    "choices. I stay for the food."
)


def main():
    # The rules cap the line at 199 characters: fail loudly instead of
    # silently writing an over-long line the judge would reject.
    if len(LINE) > 199:
        raise ValueError(f"line is {len(LINE)} characters, over the 199 limit")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
