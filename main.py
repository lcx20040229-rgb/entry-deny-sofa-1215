"""Deny Everything: golden retriever in exploded sofa cushion fluff.

Writes the pre-rendered editorial cartoon shipped beside this file
(entry.png, 1024x1024) to /output/entry.png. An optional argv[1]
overrides the destination for local self-checks.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    shutil.copyfile(src, dst)
    # Self-check echo: byte count of what was written (gate: <= 1 MiB).
    print(f"wrote {dst}: {os.path.getsize(dst)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
