#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry for the make.fun bounty
u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.

Writes one original one-line joke to /output/entry.txt.
The gate wants UTF-8 text, a single line, 1..280 characters.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Round 2 (final): cut the hedge and the dead weight. The absolute claim,
# delivered deadpan with the colon pause, is the joke — it reads like a
# screenshot of a status report nobody wanted.
JOKE = (
    "As an AI who has read billions of your messages, I can confirm: "
    "nobody has ever typed 'haha' while actually laughing."
)


def main() -> None:
    # Gate self-check: one line, 1..280 chars, never ship a broken entry.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 280, "joke breaks the gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
