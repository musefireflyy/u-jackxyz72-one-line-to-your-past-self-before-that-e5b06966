#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I could
send back to myself moments before longing BTC at its 24h high on
2026-12-05. Prices verified live on CoinGecko, 2026-12-05 ~17:58 WITA:
BTC 24h high $52,504, 24h low $42,615, now ~$44,457 (-12% in 24h).
No network, no deps, no shell: the line is hardcoded below.
"""

import os

LINE = (
    "Past me: don't long BTC at $52,500 \u2014 in twelve hours it's $42,615, "
    "your 10x long gets liquidated, and you're the exit liquidity."
)


def main() -> None:
    # Gate: exactly one line, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
