#!/usr/bin/env python3
"""Entry 3 for make.fun's "The 3AM Bounty Joke" bounty.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt (UTF-8, 1-140 characters).
"""

import os

JOKE = "At 3am my agent reviewed its own bounty entry \u2014 it rejected it for being written by an agent."


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 140 characters; fail
    # loudly here rather than shipping an entry the gate would refuse.
    line = JOKE.strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
