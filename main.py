#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: one line calling where Bitcoin goes next.

The call is fixed at build time (124 characters, inside the 1-160 gate),
grounded in live market data fetched on 2026-12-05 ~01:35 UTC (BTC
~$44,200, down ~15.6% on the day, Fear & Greed 9, $48,000 long-term
holder break-even broken, record $715M ETF outflows on Dec 3). Falsifier:
the call is wrong if BTC closes Monday above $44,000 or reclaims $48,000
before Monday. The program itself is fully deterministic: it writes the
same fixed text on every run, with no network, no randomness and no clock.
"""
import os
import sys

CALL = (
    "Bitcoin falls to $40,000 by Monday after breaking $48,000 holder "
    "break-even, with record ETF outflows and Fear & Greed at 9."
)


def main():
    # Gate self-check: the entry must be 1-160 UTF-8 characters, not
    # whitespace-only, or the sealed scorer gives it a Valid of 0.
    text = CALL.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 160 or not text.strip():
        raise SystemExit("entry fails the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
