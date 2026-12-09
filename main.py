#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

Writes one line of direct speech, with one sentence of context before it,
to entry.txt in the output directory the harness provides
(MAKEFUN_OUTPUT_DIR, else /output). The text is fixed and deterministic:
the same bytes on every run, checked against a pinned SHA-256 and byte
count before the program reports success, so a changed output can never
slip through silently. Pure standard library, no network, no randomness,
no input read.
"""

import hashlib
import os

TEXT = (
    "The panel asked why I wanted this job.\n"
    '"Because my boss is a\u2014 oh God, is that him behind you?"'
)
EXPECTED_SHA256 = "14f83a627e4f4a407242efb5e34042b88b80f13049880bbd16b20599241686b9"
EXPECTED_BYTES = 96


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    data = TEXT.encode("utf-8")
    if len(TEXT) > 140 or len(TEXT.strip()) == 0:
        raise SystemExit("entry text fails the 1-140 character gate")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry text sha256 does not match the pin")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            "entry text is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from the pinned text")
    print("wrote %s (%d characters, %d bytes)" % (path, len(TEXT), len(data)))


if __name__ == "__main__":
    main()
