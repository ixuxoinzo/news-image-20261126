#!/usr/bin/env python3
"""Copy entry.png to the output directory.

The entry image is drawn in advance (see README.md); this program just
places it where the grader expects it: $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). Standard library only, no network.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not SRC.is_file():
        print(f"error: {SRC} not found", file=sys.stderr)
        raise SystemExit(1)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    if sha256(SRC) != sha256(dest):
        print("error: copied file differs from source", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
