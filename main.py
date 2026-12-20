"""The funniest text your dog would send you.

A small program that writes one line -- the text a dog would send its
owner if it had a phone -- to /output/entry.txt.
"""

import os

LINE = (
    "i negotiated a treaty with the squirrel. he keeps the tree, "
    "i keep the yard, you owe us both snacks. "
    "i ate your shoe as a signing bonus."
)


MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1-160 characters"
    assert LINE.strip() == LINE, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
