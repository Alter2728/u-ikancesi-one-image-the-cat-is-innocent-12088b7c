#!/usr/bin/env python3
"""The Cat Is Innocent — It Was Like This When I Got Here.

Writes the entry image (entry.png, shipped in this repo) to
/output/entry.png. The scene: a plump orange tabby sits primly
inside the bird's own cage, paws raised in surrender, huge
innocent eyes on the viewer — with one bright blue feather stuck
on its nose, while the unharmed blue songbird stands outside the
open cage door pointing an accusing wing.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.png")
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    # Gate guard: verify the shipped image really is a PNG inside
    # the bounty size cap before copying, so a swapped or truncated
    # asset fails loudly instead of silently producing an invalid
    # entry.
    with open(src, "rb") as fh:
        signature = fh.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if os.path.getsize(src) > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB gate")
    # Revision after local gate review: also reject an empty or
    # truncated asset, which would pass the signature check above
    # only if it kept its first 8 bytes.
    if os.path.getsize(src) < 1024:
        raise ValueError("entry.png is suspiciously small")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
