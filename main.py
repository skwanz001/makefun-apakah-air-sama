#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer entry.

Strategy: answer "no" with a sharp class contrast, not a science lecture.
Same molecule (H2O), wildly different fate: bottled water sold for
Rp50 ribu vs. village water that makes kids sick. The punchline turns
on the wordplay "beda nasib, bukan beda rumus" — same formula, different
fate. One line, 134 characters, well under the 140-character gate.

Stdlib only: the grading sandbox installs nothing, so this program
imports nothing at all and just writes the line to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Tidak: sama-sama H\u2082O, tapi yang satu dijual Rp50 ribu per botol "
    "dan yang satu bikin anak kampung diare \u2014 beda nasib, bukan beda rumus."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
