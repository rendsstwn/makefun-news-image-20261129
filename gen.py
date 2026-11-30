#!/usr/bin/env python3
"""Render the news-image 29 Nov 2026 front page to entry.png.

Build-time only: renders the self-contained infographic.html with the
epic-infographics Playwright script at exactly 1024x1024, scale 1, then
verifies the output is a PNG of the right size and under 1 MiB.
The graded entrypoint (main.py) never runs this; it only copies entry.png.
"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, "infographic.html")
OUT = os.path.join(HERE, "entry.png")
RENDER = os.path.expanduser(
    "~/workspace/custom-skills/epic-infographics/scripts/render.mjs"
)
MAX_BYTES = 1_048_576


def main() -> int:
    cmd = [
        "node", RENDER, HTML, OUT,
        "--width", "1024", "--height", "1024", "--scale", "1",
    ]
    print("rendering:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    size = os.path.getsize(OUT)
    with open(OUT, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("ERROR: entry.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"ERROR: entry.png is {width}x{height}, need 1024x1024",
              file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"ERROR: entry.png is {size} bytes, over 1 MiB limit",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print(f"entry.png: {size} bytes, 1024x1024, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
