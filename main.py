#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Writes one 280-character forecast — a specific BTC/USD price for
21:00 WIB on 5 December 2026 plus the reasoning behind it — to
/output/entry.txt. Deterministic: the same bytes on every run.
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "BTC $54,200 at 21:00 WIB on 5 December 2026: after an 11.7% "
    "flush to $52,541, dip buyers defend the $52k shelf and an "
    "oversold bounce retests $54k; a daily close below $52,000 "
    "voids the call."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
