# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 12 trading day(s)

**Beating buy-and-hold SPY by 1.15 points.** Only 12 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -3.88% | -5.02% |
| Equity | $94,638.13 | $93,509.81 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$3,815.66 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$5,122.52 (-5.20%) |
| Trades | 113 |
| Win rate | 19% |
| Avg win / avg loss | $358.39 / -$136.79 |
| Profit factor | 0.63 |
| Max drawdown | -5.50% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 12 |
| Longs | 54 trades, -$4,618.85 |
| Shorts | 59 trades, $55.61 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.078%** over 201 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.247%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 5 | +2.491 | +2.174 | 2/5 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-07 | -$733.35 | -0.77% | -0.51% | 10 | 0 |
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |
| 2026-11-20 | -$1,443.03 | -1.44% | -2.81% | 16 | 0 |
| 2026-11-19 | $916.84 | +0.92% | -2.80% | 9 | 1 |
| 2026-11-18 | -$198.80 | -0.20% | -0.38% | 8 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-07 | IONQ | short | 612 | 30.84 | 31.18 | -$210.40 |
| 2026-12-07 | LULU | short | 186 | 101.5 | 102.16 | -$122.45 |
| 2026-12-07 | SHOP | long | 123 | 153.6 | 152.48 | -$137.76 |
| 2026-12-07 | CRWV | long | 408 | 46.45 | 45.71 | -$303.08 |
| 2026-12-07 | NOW | short | 223 | 85.1 | 85.82 | -$161.67 |
| 2026-12-07 | SNDK | short | 215 | 88.48 | 89.66 | -$253.24 |
| 2026-12-07 | MOD | short | 97 | 194.4 | 197.77 | -$326.30 |
| 2026-12-07 | IBM | short | 69 | 274.14 | 275.18 | -$71.76 |
| 2026-12-07 | SMCI | short | 831 | 22.82 | 23.17 | -$289.94 |
| 2026-12-07 | AFRM | long | 304 | 62.35 | 62.26 | -$25.84 |
| 2026-12-04 | USO | long | 138 | 137.9 | 138.42 | $71.76 |
| 2026-12-04 | SNOW | long | 64 | 296.95 | 294.94 | -$128.64 |
| 2026-12-04 | TTD | long | 1177 | 16.28 | 16.15 | -$152.77 |
| 2026-12-04 | ARM | short | 119 | 160.08 | 162.47 | -$283.86 |
| 2026-12-04 | MSFT | short | 42 | 454.22 | 455.99 | -$74.34 |
