# makefun-solana-formula-1208

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/theo1603/makefun-solana-formula-1208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/theo1603/makefun-solana-formula-1208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for daily Solana market research: a 07:00 UTC snapshot plus hourly loop that checks feed sanity first, then regime, price/flow, on-chain activity and sentiment — in that order — with named sources (Pyth, Jupiter, Birdeye, Helius, DefiLlama, Dune, LunarCrush), numeric thresholds (ATR multiples, volume medians, z-scores), a 2-of-3 confirmation rule separating noise from actionable signals, tiered P1/P2 alert routing with deduplication, and explicit quiet-Sunday and violent-day modes. `main.py` (Python 3, stdlib only, no network, deterministic) writes the formula to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rheoteho16&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
