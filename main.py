#!/usr/bin/env python3
"""Copy-only entrypoint for the news-image 29 Nov 2026 entry.

Reads the pre-rendered entry.png bundled in this repository, checks its
PNG signature, and writes it to $MAKEFUN_OUTPUT_DIR (or /output).
Python standard library only. No rendering, no network, no deletion of
the output directory (in the grader /output is a mount; only mkdir if
missing, then write the file). Verifies the sha256 of the written copy.
"""
import hashlib
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_SIGNATURE:
        print("ERROR: bundled entry.png has a bad PNG signature",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    with open(dst, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("ERROR: written entry.png sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
