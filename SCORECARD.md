# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 15 trading day(s)

**Beating buy-and-hold SPY by 1.30 points.** Only 15 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -5.77% | -7.07% |
| Equity | $92,774.79 | $91,497.20 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$5,679.00 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$7,254.55 (-7.37%) |
| Trades | 137 |
| Win rate | 18% |
| Avg win / avg loss | $374.44 / -$135.83 |
| Profit factor | 0.59 |
| Max drawdown | -7.36% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 15 |
| Longs | 68 trades, -$5,674.74 |
| Shorts | 69 trades, -$687.22 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.083%** over 224 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.247%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 6 | +1.910 | +1.620 | 2/6 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-10 | -$320.90 | -0.34% | -1.74% | 9 | 0 |
| 2026-12-09 | -$531.55 | -0.57% | -0.17% | 8 | 0 |
| 2026-12-08 | -$995.96 | -1.05% | +0.29% | 7 | 0 |
| 2026-12-07 | -$733.35 | -0.77% | -0.51% | 10 | 0 |
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-10 | NET | short | 53 | 345.54 | 348.83 | -$174.37 |
| 2026-12-10 | ADBE | long | 90 | 205.11 | 204.23 | -$79.59 |
| 2026-12-10 | SOFI | short | 1407 | 13.21 | 12.78 | $605.29 |
| 2026-12-10 | PLTR | long | 98 | 190.74 | 189.24 | -$147.51 |
| 2026-12-10 | LULU | long | 189 | 98.53 | 97.76 | -$145.71 |
| 2026-12-10 | CAT | short | 34 | 548.13 | 550.22 | -$71.08 |
| 2026-12-10 | RIVN | long | 1680 | 11.09 | 11.01 | -$130.38 |
| 2026-12-10 | AVGO | long | 55 | 335.06 | 333.58 | -$81.37 |
| 2026-12-10 | GM | short | 229 | 81.12 | 81.54 | -$96.18 |
| 2026-12-09 | NU | long | 1446 | 12.99 | 12.93 | -$86.76 |
| 2026-12-09 | COIN | long | 173 | 107.63 | 106.8 | -$143.92 |
| 2026-12-09 | ADBE | short | 88 | 212.02 | 212.99 | -$85.36 |
| 2026-12-09 | RBLX | long | 270 | 69.17 | 68.73 | -$118.55 |
| 2026-12-09 | PLAB | short | 917 | 20.3 | 20.63 | -$301.67 |
| 2026-12-09 | RIVN | short | 1616 | 11.55 | 11.65 | -$154.24 |
