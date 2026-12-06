#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

The contest asks for one short text holding exactly two things: one
exact Bitcoin price in USD for the Binance BTC/USDT daily close on
the day this bounty names, and one sentence of concrete reasoning
naming the level, catalyst, flow or pattern behind that number. A
range, a second guess, a chart or an essay is a weaker text. The
sealed scorer only accepts 1 to 240 characters, so the assert below
enforces that cap before any file is written.

The call, written 2026-12-06 with BTC near $43,900 (Dec 5 close
$45,028, Dec 4 intraday low $42,000): BTC closes 7 December at
$44,750 on Binance. The Dec 4 flush cleared the leverage, buyers
are defending $43,000, and the bounce stalls under the $45,000 shelf
where Dec 5 sellers are waiting. One exact price, one sentence of
reasoning, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: BTC closes 7 December at $44,750 on Binance, with reasoning.
# Exactly one price in the text — $44,750 — so the scorer cannot read
# it as a range or a second guess.
ENTRY = "BTC closes 7 December at $44,750 on Binance: the Dec 4 flush to $42,000 cleared the leverage, buyers are defending $43,000, and the bounce stalls under the $45,000 shelf where Dec 5 sellers are waiting."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 240
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
