#!/usr/bin/env python3
"""Write one line: the best excuse for being late again.

The car started, but the keys did not — they were in yesterday's jacket,
which is in the laundry, which is why the speaker is here in slippers.
A chain of small failures, each more absurd, still believable.
"""
import os

ENTRY = "My car started, my keys didn't — they were in yesterday's jacket, which is in the laundry, which is why I'm here in slippers."

# The entry is one line, exactly 125 characters, with no trailing newline.
# Funny first, believable second: a chain of small failures (keys, jacket,
# laundry, slippers) that escalates and stays plausible.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
