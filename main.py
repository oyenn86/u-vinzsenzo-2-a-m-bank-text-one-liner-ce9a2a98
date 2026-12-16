#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — make.fun entry.

Entry slug: u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.

Character gate: the bounty requires a single line of 1-179 characters.
The chosen line below is exactly 112 characters, so it sits safely
inside that gate. The program is fully deterministic: it always emits
the same fixed line, with no randomness, no network access, and no
input. It writes the line to /output/entry.txt with no trailing
newline (falling back to a local output/ directory if /output is not
writable) and prints the same line to stdout. Python 3 stdlib only.
"""
import os
from pathlib import Path

# Chosen line; length verified against the bounty gate.
ENTRY = "It's me, your balance: that $84 karaoke machine at 2 A.M. was bold, and I'll be performing silence until payday."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
