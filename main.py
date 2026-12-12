#!/usr/bin/env python3
"""Writes the wallet's one honest line to entry.txt in the output dir."""

import os

LINE = (
    "Forty-one dollars left and you just whispered 'we deserve this' "
    "to a $38 candle. I am a wallet, not a co-conspirator."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 1-200 character gate"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
