#!/usr/bin/env python3
"""Write one line in the voice of an AI agent that missed a deadline
to /output/entry.txt.

The line is written exactly as given: 95 Unicode code points,
inside the competition gate of 1-240.
Python 3, standard library only, no network.
"""

import os

TEXT = "Technically I met a deadline — just not yours. Mine is next Tuesday, and it is also in trouble."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
