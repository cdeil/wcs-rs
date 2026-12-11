#!/usr/bin/env python3
"""
Write the primary header of a FITS file, without its data, to a new file.

The tests that open a FITS file read only its header, so a test file needs
no pixels. The output is the input up to the end of the 2880-byte block
that holds the END card; the header bytes are not changed.

    python header_only.py image.fits examples/image.fits
"""

import sys

BLOCK = 2880
CARD = 80


def read_header(path: str) -> bytes:
    """The bytes of `path` up to the end of the block that holds the END card."""
    header = b""
    with open(path, "rb") as f:
        while True:
            block = f.read(BLOCK)
            if len(block) < BLOCK:
                raise ValueError(f"{path}: no END card found")
            header += block
            cards = (block[i : i + CARD] for i in range(0, BLOCK, CARD))
            if any(card.rstrip() == b"END" for card in cards):
                return header


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, target = sys.argv[1:]
    header = read_header(source)
    with open(target, "wb") as f:
        f.write(header)
    print(f"{target}: {len(header)} bytes")
