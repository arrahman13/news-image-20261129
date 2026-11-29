#!/usr/bin/env python3
"""Copy-only entrypoint for the news-image-20261129 submission.

This module NEVER renders anything. It copies the pre-built, committed
entry.png to the grading location and verifies its SHA-256 digest first,
so a corrupted or swapped image fails loudly instead of being graded.
Standard library only; no third-party imports.
"""
import hashlib
import os
import shutil
import sys

# SHA-256 of the committed entry.png (final render, verified 29 Nov 2026).
ENTRY_SHA256 = "627538c9a6eb0a85b2b392fd8c5626f7df3b88afab5aa0151909638167f3d341"
ENTRY_NAME = "entry.png"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)
    if not os.path.isfile(src):
        print(f"error: {ENTRY_NAME} not found next to main.py", file=sys.stderr)
        return 1
    if ENTRY_SHA256 == "PENDING":
        print("error: ENTRY_SHA256 not set; refusing to copy an "
              "unverified image", file=sys.stderr)
        return 1
    actual = _sha256(src)
    if actual != ENTRY_SHA256:
        print(f"error: SHA-256 mismatch for {ENTRY_NAME}:\n"
              f"  expected {ENTRY_SHA256}\n  actual   {actual}",
              file=sys.stderr)
        return 1
    dest = argv[1] if len(argv) > 1 else os.path.join(os.getcwd(), ENTRY_NAME)
    shutil.copyfile(src, dest)
    print(f"copied {ENTRY_NAME} -> {dest} (sha256 {actual})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
