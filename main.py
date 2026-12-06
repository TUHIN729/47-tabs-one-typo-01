#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 12 proved the typo was "
    "load-bearing, tab 31 proved it was a feature, and tab 47 is the "
    "incident report I file against myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
