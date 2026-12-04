#!/usr/bin/env python3
"""Write the SOL Tomorrow price call to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, Python 3 standard library only. No network, no clock,
no randomness. Writes entry.txt ONLY to $MAKEFUN_OUTPUT_DIR (default
/output) and nowhere else.
"""

import os
import sys

CALL = (
    "SOL closes tomorrow at $68.50. SOL reclaimed $65 and is up 1.8% "
    "while BTC falls 6.3%, so relative strength and short-covering above "
    "$67 carry it higher; losing $65.00 breaks the reclaim and opens $62."
)


def count_sentences(text: str) -> int:
    """Count sentences by splitting on sentence-ending punctuation that
    is followed by a space or the end of the text, so decimal points in
    prices (68.50, 65.00) are not mistaken for sentence ends."""
    import re

    parts = [p for p in re.split(r"[.!?](?:\s+|$)", text) if p.strip()]
    return len(parts)


def main() -> int:
    text = CALL
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 300:
        print(f"entry must be 1-300 characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= count_sentences(text) <= 2:
        print(f"entry must be 1-2 sentences, got {count_sentences(text)}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    # Confirm the file on disk is byte-for-byte the validated text.
    with open(path, "rb") as f:
        if f.read() != data:
            print("written entry does not match validated text",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
