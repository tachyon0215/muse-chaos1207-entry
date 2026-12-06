#!/usr/bin/env python3
"""Write the entry text to entry.txt (revised version).

Revision pass: the ATM queue now hits a number, rent is due in cash
only, and the teller's line is a whispered direct quote about an eaten
paycheck, so the single line carries scene, figure, spoken voice and
jobs/credit economics inside the 140-character gate.
"""
import os
from pathlib import Path

TEXT_BODY = "By March 2027 the ATM queue hits 400 people, rent is due in cash only, and the teller whispers: 'The system ate your paycheck again.'"
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 140

def main() -> None:
    if TEXT_BODY != TEXT_BODY.strip():
        raise ValueError("entry has surrounding whitespace")
    if "\n" in TEXT_BODY or "\r" in TEXT_BODY:
        raise ValueError("entry must be a single line")
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
