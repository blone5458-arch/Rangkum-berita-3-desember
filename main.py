#!/usr/bin/env python3
"""Entry program for make.fun bounty 'Sum up 3 December's world news in one image'.

Writes one image to /output/entry.png by copying the pre-rendered editorial
image held in this repository at assets/entry.png.

- Standard library only (Python 3.13 compatible), no network access.
- Deterministic: the output bytes are exactly the asset bytes on every run.
- The destination can be overridden with the ENTRY_OUTPUT environment
  variable (used only for local testing); the default is /output/entry.png.
"""
import os
import shutil
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "assets" / "entry.png"
DEFAULT_OUTPUT = "/output/entry.png"


def main() -> None:
    dest = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, dest)
    print(f"Wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
