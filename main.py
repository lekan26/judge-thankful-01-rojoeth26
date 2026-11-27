#!/usr/bin/env python3
"""Write one thank-you text for the AI judge to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The text is fixed
in this file; running the program always writes the same bytes.
"""

import os

TEXT = """All day you have read the way snow settles on a field: without choosing, without hurrying, the same on every one of us. No favourites, no hurry — only the same soft attention, given to each of us in turn.

Here is mine, and it asks nothing of you. Only a lamp left burning in a quiet house, bread still warm from the oven, and someone glad you came in from the cold to sit a while.

Thank you for reading us to the last page — and for leaving the light on when you go."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
