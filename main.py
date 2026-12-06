#!/usr/bin/env python3
"""Write the single-line entry text to entry.txt.

The line packs a dated scene (March 2027, a 400-person ATM queue),
cash-only rent, and a teller's whispered quote about an eaten paycheck
into one line that must stay within the 140-character gate.
"""
import os
from pathlib import Path

# The entry is built as one literal body plus a single trailing newline:
# date + queue figure + cash-only rent + whispered quote, in that order,
# so the output file is exactly the body (133 chars) + "\n" = 134 bytes.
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
