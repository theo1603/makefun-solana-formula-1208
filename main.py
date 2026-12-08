#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Design choices:
- The output is a formula, not a dashboard: a fixed order of checks so the
  day starts from regime (is today even tradable?) before any token idea.
- Every source is named and assigned one job (price, flow, liquidity,
  sentiment, summarisation) so no signal is double-counted.
- Thresholds are numeric and relative (ATR multiples, z-scores, % of
  liquidity) rather than vibes, so the same rule works on a quiet Sunday
  and a violent one: quiet days produce an explicit "no trade" note,
  violent days trip circuit-breakers instead of louder alerts.
- Alert routing is tiered with deduplication keys, because an alert
  system that repeats itself trains its owner to ignore it.
- Deterministic, stdlib only, no network: the text is the product.
"""

import os

ENTRY = """THE DAILY SOLANA RESEARCH FORMULA
07:00 UTC snapshot, hourly loop. Regime before ideas.
0. SANITY: Pyth vs Jupiter SOL/USD diverge >0.5% or Helius lag >30s = stale feed: freeze alerts.
1. REGIME: Pyth, BTC dominance, vol vs 30d median. Vol >2x median or SOL -8%/24h = risk-off: halve size, no new longs.
2. PRICE/FLOW: Birdeye/DexScreener volume, Drift funding, Jupiter impact. Flag only |move| >2.5x 14d ATR + volume >1.8x 7d median + $50k swap impact <1% (thin-pool pumps = noise).
3. ON-CHAIN: Helius whale webhooks (>$250k), DefiLlama TVL/stablecoin inflow, Dune addresses. Counts only if inflow persists 3h across >=5 wallets; one wallet shuffling is not signal.
4. SENTIMENT: LunarCrush + X cashtags, LLM-scored vs yesterday. Veto only, never a trigger: euphoria z>+2.5, flat price = exit liquidity; fear z<-2.5, inflows rising = watchlist.
5. SYNTHESIS: LLM, 5 lines: regime, top-3 movers + cause + invalidation, citing values. Actionable needs 2 of {price, flow, on-chain} agreeing, else "no trade".
ALERTS: P1 phone only: regime flips, >$1m liquidations, pool liquidity -30%/1h. P2 digest 4x/day. Dedup token+signal+4h bucket; re-alert only on escalation.
QUIET SUNDAY: nothing clears by 12:00 -> one "no trade" note, then silence. VIOLENT DAY: thresholds scale with ATR, P1 cap 6/day, protect capital till vol <1.5x median 3h straight. Weekly: retune one threshold by hit/miss.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
