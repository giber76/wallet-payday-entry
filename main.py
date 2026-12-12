"""Your Wallet the Day After Payday: One Honest Line.

Writes the single entry line (entry.txt, beside this file) verbatim to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set (for local runs outside the grader).

The line is the wallet itself: one glorious hour holding the whole
paycheck, then the exact culprits itemised -- rent, the cousin
wedding envelope, emergency tacos -- and the twist last: $6.12 and flat.
155 characters, one line, no trailing newline.
The wallet speaks in first person from the first word.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    line = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} characters, outside 1-200")
    if "\n" in line or line != line.strip():
        raise SystemExit("entry must be one unpadded line, no trailing newline")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("written entry does not match entry.txt")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
