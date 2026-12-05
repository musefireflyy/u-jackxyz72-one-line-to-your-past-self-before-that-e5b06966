# One Line to Your Past Self Before That Trade

[![One Line to Your Past Self Before That Trade](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/musefireflyy/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/musefireflyy/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

make.fun bounty entry: **One Line to Your Past Self Before That Trade** — one line only, the warning you wish you could send back to yourself right before that one trade.

## The entry

`main.py` (Python 3.13, no dependencies, no network) writes exactly one hardcoded line to `/output/entry.txt`:

> Past me: don't long BTC at $52,500 — in twelve hours it's $42,615, your 10x long gets liquidated, and you're the exit liquidity.

The prices are real, verified live on CoinGecko on 2026-12-05: BTC's 24h high was $52,504 and its 24h low $42,615, a ~12% crash in a single day. Longing the top with leverage into that drop is the trade every trader would undo.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is deterministic: one line, 128 characters, valid UTF-8.
