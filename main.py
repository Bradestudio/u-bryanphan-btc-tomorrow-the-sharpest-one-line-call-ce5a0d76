#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for tomorrow (11 Dec 2026) plus the single catalyst behind it.

Call basis (checked 10 Dec 2026, ~08:10 WIB):
- BTC spot ~$50,100-50,400, just reclaimed $50,000 after the Fed's
  25bp rate hike to 4.25% on 9 Dec (daily close 9 Dec: $50,306,
  up from the $40,833 low on 5 Dec).
- US spot Bitcoin ETFs drew $632 million of net inflows over two
  trading days (Mon $214M + Tue $418M, biggest single day since
  21 Oct), ending a six-week, $7.8B outflow streak (SoSoValue).
- $52,000 is a clean round level ~4% above spot: continuation of
  the post-FOMC relief rally, not a leap.
"""
import os

PRICE = "$52,000"
FLOW = "$632 million of spot ETF inflows over two days"
DIRECTION = "extend the post-Fed-hike rebound past $50,000"

ENTRY = "Bitcoin closes tomorrow at %s as %s %s." % (PRICE, FLOW, DIRECTION)


def main():
    assert 1 <= len(ENTRY) <= 160, "entry length %d out of range" % len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "  " not in ENTRY, "no double spaces in one-line call"
    assert ENTRY.startswith("Bitcoin closes tomorrow at $52,000"), "price call first"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
