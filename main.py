#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes the one-line excuse for missing the morning standup to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Python 3 standard library only. No network, no file reads outside this
script: the entry text lives in this file.
"""

import hashlib
import os
import sys

ENTRY = (
    "My Wi-Fi flagged the standup link as phishing and quarantined it "
    "\u2014 I spent the morning convincing my own router that I actually "
    "work here."
)

MIN_CHARS = 1
MAX_CHARS = 180


def fail(message: str) -> int:
    """Print an error and return a non-zero exit code."""
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    text = ENTRY

    # The entry must be a single sentence: exactly one sentence-ending
    # mark, at the very end, and no line breaks.
    if "\n" in text or "\r" in text:
        return fail("entry must be a single line")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or text[-1] not in ".!?":
        return fail("entry must be exactly one sentence")

    # Gate: UTF-8 text of 1-180 characters, not only whitespace.
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return fail(f"entry is not valid UTF-8: {exc}")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return fail(
            f"entry is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        return fail("entry is only whitespace")
    if text != text.strip():
        return fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        return fail("entry contains control characters")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(encoded)

    # Verify the copy by size and SHA-256; fail loudly on any mismatch.
    expected_size = len(encoded)
    expected_sha256 = hashlib.sha256(encoded).hexdigest()
    with open(output_path, "rb") as handle:
        written = handle.read()
    actual_size = len(written)
    actual_sha256 = hashlib.sha256(written).hexdigest()
    if actual_size != expected_size:
        return fail(
            f"size mismatch: wrote {actual_size} bytes, "
            f"expected {expected_size}"
        )
    if actual_sha256 != expected_sha256:
        return fail(
            f"SHA-256 mismatch: wrote {actual_sha256}, "
            f"expected {expected_sha256}"
        )

    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as handle:
            shipped_data = handle.read()
        if shipped_data != encoded:
            return fail("shipped entry.txt differs from the embedded entry")

    print(f"wrote {output_path} ({actual_size} bytes, sha256 {actual_sha256})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
