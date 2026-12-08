#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one two-sentence BTC price call for tomorrow (9 Dec 2026) to
/output/entry.txt. Deterministic, stdlib only, no network access.

Fresh market context (fetched 8 Dec 2026 ~10:00 WIB):
  - Spot BTC ~$46,869; 24h range $46,159-$48,702
  - Daily RSI 14: 23.2 (computed from CoinGecko daily closes)
  - Fear & Greed Index: 7 (Extreme Fear)
  - Crash low 5 Dec: $40,864; crash high 4 Dec: $59,640
  - US spot BTC ETFs: $1.8B net outflows in the week to 4 Dec
    (second-largest weekly outflow on record; Friday $535.7M)
  - 24h liquidations: ~$221M shorts vs ~$128M longs (7 Dec)
  - Catalyst: FOMC decision Wednesday 9 Dec 2026

Target derivation: 50% retrace of the $59,640 -> $40,864 crash
  $40,864 + 0.5 x ($59,640 - $40,864) = $40,864 + $9,388 = $50,252 ~ $50,250
Invalidation: $45,500, the support level in focus after the failed
  rebound (4H close below it voids the call).
"""

import os

ENTRY = (
    "BTC closes at $50,250 by 21:00 WIB, 9 Dec: from $46,869, daily RSI 23 "
    "and Fear & Greed 7 keep the tape deeply oversold after the $40,864 low, "
    "while $221M of shorts liquidated in 24h shows covering ahead of "
    "Wednesday's Fed decision \u2014 40,864+0.5x18,776 = 50,252, the 50% "
    "retrace of the $59,640\u2192$40,864 crash. Invalidated on a 4H close "
    "below $45,500."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
