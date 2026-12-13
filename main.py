#!/usr/bin/env python3
"""Deliver one courtroom-grade excuse for being late.

The whole entry is a single sentence. This script guards that
sentence, writes it to the expected output file, then reads the
file back so a silent short write can never pass unnoticed.
"""

import os
import sys
import unicodedata
from pathlib import Path

LINE = (
    "Sorry I'm late — the courthouse mistook me for Juror No. 6, "
    "and I couldn't leave until we'd acquitted Dale of stealing his own boat."
)


def check_line(text):
    """Raise ValueError unless text is one clean, printable line."""
    if not text or not text.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on exactly one line")
    for index, ch in enumerate(text):
        category = unicodedata.category(ch)
        if category.startswith("C") or category in ("Zl", "Zp"):
            raise ValueError(
                f"forbidden character U+{ord(ch):04X} at position {index}; "
                "only ordinary printable text may reach entry.txt"
            )
    if text != text.strip():
        raise ValueError("the excuse must not carry leading or trailing space")
    if not 1 <= len(text) + 1 <= 200:
        raise ValueError("written file must total 1-200 characters")


def output_path():
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main():
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE + "\n"
    target.write_text(payload, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    if read_back != payload:
        print("error: read-back does not match what was written", file=sys.stderr)
        return 1
    print(f"wrote {len(payload)} characters to {target}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
