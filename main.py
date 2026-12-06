#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review -- make.fun entry.

Running this program produces the entry file the competition scores:
a single sentence reviewing the Moon as if it were a restaurant.
The file lands at /output/entry.txt, or at
$MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# One breath, one verdict: the review has to land the atmosphere joke and
# the bill joke in a single sentence.
ENTRY = "The Moon: breathtaking views, zero atmosphere — the tasting menu is dust, the wine list is empty, the bill is astronomical, but I'd still book a table for the cheese course alone."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
