#!/usr/bin/env python3
"""Four Words, One Room: write the line to /output/entry.txt.

Stdlib only, deterministic: the same bytes on every run.
"""

import hashlib
import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

LINES = (
    "The panel asked why I wanted this job.",
    '"Because my boss is a\u2014 oh God, is that him behind you?"',
)

TEXT = "\n".join(LINES)

PIN_SHA256 = "14f83a627e4f4a407242efb5e34042b88b80f13049880bbd16b20599241686b9"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    data = TEXT.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert len(TEXT) == 94, "char count moved: %d" % len(TEXT)
    assert len(data) == 96, "byte count moved: %d" % len(data)
    assert digest == PIN_SHA256, "hash moved: %s" % digest
    with open(OUT_FILE, "wb") as fh:
        fh.write(data)
    print("wrote %s: %d chars, %d bytes, sha256 %s"
          % (OUT_FILE, len(TEXT), len(data), digest))


if __name__ == "__main__":
    main()
