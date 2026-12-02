#!/usr/bin/env python3
"""make.fun entry — The Worst Git Commit Message One-Liner.

Writes the champion one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), then reads it back and checks the bytes
and the SHA-256 digest match exactly.

Champion (64 chars, gate 1-140):
    removed the code that was breaking everything (it was the tests)
"""
import hashlib
import os
import sys

LINE = 'removed the code that was breaking everything (it was the tests)'
MAX_CHARS = 140


def checked(line: str) -> bytes:
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain a double space")
    data = line.encode("utf-8")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    return data


def run() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = checked(LINE)
    digest = hashlib.sha256(data).hexdigest()
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data or hashlib.sha256(back).hexdigest() != digest:
        print("verify failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes (sha256 {digest[:12]}) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
