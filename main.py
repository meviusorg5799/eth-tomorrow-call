#!/usr/bin/env python3
"""Write the ETH tomorrow price call to /output/entry.txt.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8 text, 1-600 characters, not only whitespace), and writes it
plus a trailing newline to the output directory.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1

    try:
        raw = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # Normalize once: the gate, the output, and the reported count
    # all see the same text (no trailing newline).
    text = raw.rstrip("\n")
    if not (1 <= len(text) <= 600):
        print(f"error: entry is {len(text)} characters, must be 1-600",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
