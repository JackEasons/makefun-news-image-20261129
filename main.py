#!/usr/bin/env python3
"""Entrypoint for the 29 November 2026 news image.

The image is pre-rendered and shipped as entry.png next to this file.
This script only copies that file into the judge's output directory.
It never renders, never touches the network, and never writes into the
repository directory.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(f"copied {source} -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
