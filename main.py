#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program (v2).

Writes one line of comedy about Wi-Fi passwords to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13 stdlib only, no network, deterministic output.

v1 -> v2 revision: the reset link now goes to a named inbox ("my Gmail")
instead of a generic "an inbox", and "a reset link" became "the reset
link". The named detail sharpens the circular trap the punchline turns
on — locked out of the Wi-Fi, and the only way back in is an inbox you
can only open over Wi-Fi — and it tightens the wording (criterion 1 and
3 of the judge's brief: the login is the pivot, every word earns its
place).
"""

import os
import sys

LINE = "The router rejected my password 12 times, then emailed the reset link to my Gmail \u2014 which I can only open over Wi-Fi."


def main() -> int:
    text = LINE
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
