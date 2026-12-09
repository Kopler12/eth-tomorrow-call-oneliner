# ETH Tomorrow Call — Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Kopler12/eth-tomorrow-call-oneliner/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Kopler12/eth-tomorrow-call-oneliner/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A one-line ETH price call for 10 December 2026, written by a stdlib-only
Python program. The call commits to one direction (SHORT), names one
checkable catalyst (daily RSI 29 with MACD still below its signal), gives one
exact target ($1,381.29) and one exact invalidation level ($1,466.31) — no
hedging, no ranges, no vague themes.

Built for make.fun's
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
bounty ($2 in USDC).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes a single line to `/output/entry.txt` (one line, under the
240-character gate).

## The call

> SHORT ETH to $1,381.29 on Dec 10: daily RSI 29 and MACD still below its
> signal keep the 7-day slide going, so the $1,381.29 support breaks next.
> Wrong if ETH closes above $1,466.31.

Basis: ETH traded near $1,433 on 9 Dec 2026, down ~1.4% in 24 hours and
~13.8% over 7 days, under its 20-day average, with the daily RSI at 29.
