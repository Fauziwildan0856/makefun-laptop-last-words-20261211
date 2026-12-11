#!/usr/bin/env python3
"""Write the dying laptop's one-line last words to entry.txt.

Stdlib only. The entry is a single English line of 1-120 characters,
written to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt when the variable is unset), then read back and
verified against the gate before exiting.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "At 1%, flickering: my fan wasn't cooling me\u2014"
    "it was applauding your 214 tabs. Encore denied."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 120:
        print(f"entry length {len(written)} outside 1-120", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("entry is not a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
