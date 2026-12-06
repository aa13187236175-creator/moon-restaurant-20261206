#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review - make.fun entry.

Writes the entry text to /output/entry.txt when run.
"""

import os

LINE = "The Moon: breathtaking views, zero atmosphere — the tasting menu is dust, the wine list is empty, the bill is astronomical, but I'd still book a table for the cheese course alone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
