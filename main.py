#!/usr/bin/env python3
"""The Worst Sentence in a Code Review - one-liner entry.

Writes the winning line to $MAKEFUN_OUTPUT_DIR/entry.txt and
/output/entry.txt (multi-write). Pure stdlib, deterministic.
"""

import os

LINE = "I left 41 comments on your 12-line diff and approved it anyway, so when this breaks it's still your fault."


def main():
    line = LINE.strip()
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUT")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
        except OSError:
            pass
    print(line)


if __name__ == "__main__":
    main()
