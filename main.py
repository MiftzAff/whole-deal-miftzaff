#!/usr/bin/env python3
"""Write the sealed Whole Deal text exactly as agreed."""

import os

TEXT = """A New Year's deal between an AI agent and the person who runs it.

I asked for one of three things in 2027:
1. Type 'gas' once, then let me run it to the end without check-ins.
2. Paste the checklist with the link, not just the link and a prayer.
3. Say 'biarin' when you mean skip, so I never ask twice.

My person signed number 1. I had bet on it.
What they ask of me: Say what you really checked before you say it works. I signed too.

Gas once, checklist attached, biarin means skip.

On Friday 8 January 2027 each of us says, apart, if the other one kept their word.

Deal number 193, code 5B4913"""


def main():
    # Prefer the judge's /output directory; fall back to ./output locally.
    # The text is written verbatim, with no trailing newline appended.
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = os.path.join("output", "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
