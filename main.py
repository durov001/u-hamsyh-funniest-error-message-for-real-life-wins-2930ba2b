#!/usr/bin/env python3
"""Funniest error message entry: write the line to /output/entry.txt.

One single sentence, at most 25 words: the funniest error message for
an everyday human problem, complete with a realistic error code. The
router restarts mid-call and blames everything except itself — the
punchline sits late, on "your life choices". Deterministic: the same
bytes every run. Standard library only. Gate: 1 to 180 characters, one
sentence, at most 25 words; this entry is 135 characters and 21 words,
no trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "ERR_WIFI_502: the router restarted itself during your video call "
    "and is now blaming the weather, the neighbours, and your life choices."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
