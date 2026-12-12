"""Wallet-payday one-liner entrypoint.

The deliverable is a single honest line spoken by the wallet itself
the morning after payday. This program copies that line, unchanged,
from entry.txt beside it into the grader output directory.

Design notes:
- The line lives in entry.txt so the text is reviewable on its own.
- Validation is strict: exactly one line, no padding, 1..200 chars,
  matching the competition gate before anything is written.
- Output goes to $MAKEFUN_OUTPUT_DIR when set (local runs), else
  /output (the grader), and is read back to prove byte equality.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.txt"
MAX_CHARS = 200


def load_line() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry.txt must hold exactly one line")
    if text != text.strip() or not text:
        raise SystemExit("entry.txt must be one unpadded, non-empty line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def emit(line: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("round-trip mismatch writing entry.txt")
    return target


def summarise(line: str) -> str:
    # One-line audit trail for local runs: length plus the closing
    # twist, so a human can eyeball the entry without opening files.
    twist = line.rsplit(" ", 3)[-3:]
    return f"{len(line)} chars, ends: {' '.join(twist)}"


def main() -> int:
    line = load_line()
    target = emit(line)
    print(f"entry written: {target} ({summarise(line)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
