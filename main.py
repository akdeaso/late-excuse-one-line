#!/usr/bin/env python3
"""Emit the single late excuse for this bounty entry.

The joke is a wrong-role confession: one specific person, Dale,
one specific seat, Juror No. 6, and a verdict nobody needed.
"""

import os
import sys
import unicodedata
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 the courthouse mistook me for Juror No. 6, "
    "and I couldn't leave until we'd acquitted Dale of stealing his own boat."
)


def check(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    for ch in text:
        if unicodedata.category(ch) in {"Cc", "Cf", "Zl", "Zp"}:
            raise ValueError("entry contains a forbidden separator or control")
    payload = text + "\n"
    if not 1 <= len(payload) <= 200:
        raise ValueError("written file must total between 1 and 200 characters")
    return payload


def main():
    payload = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back did not match what was written")
    print(f"wrote {len(payload)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
