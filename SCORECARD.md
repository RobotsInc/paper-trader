# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-12 - 9 trading day(s)

**Beating buy-and-hold SPY by 3.92 points.** Only 9 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -0.74% | -4.66% |
| Equity | $99,259.55 | $95,337.84 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$740.45 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$1,686.02 (-1.69%) |
| Trades | 82 |
| Win rate | 26% |
| Avg win / avg loss | $350.01 / -$125.90 |
| Profit factor | 0.96 |
| Max drawdown | -1.62% |
| Best / worst day | $916.84 / -$1,443.03 |
| Green days | 4 of 9 |
| Longs | 37 trades, -$3,266.04 |
| Shorts | 45 trades, $2,936.52 |

## Is the AI news filter helping?

The AI blocked 11 trade(s) the rules wanted. Simulated outcome of those trades: $332.97 -> the filter has **cost $332.97 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.070%** over 133 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.714%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 2 | +3.298 | +2.876 | 1/2 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |
| 2026-11-20 | -$1,443.03 | -1.44% | -2.81% | 16 | 0 |
| 2026-11-19 | $916.84 | +0.92% | -2.80% | 9 | 1 |
| 2026-11-18 | -$198.80 | -0.20% | -0.38% | 8 | 0 |
| 2026-11-17 | $882.79 | +0.90% | -1.03% | 8 | 0 |
| 2026-11-16 | $100.00 | +0.10% | -1.43% | 8 | 5 |
| 2026-11-13 | -$486.51 | -0.49% | -0.97% | 5 | 0 |
| 2026-11-12 | -$1,055.34 | -1.05% | +0.37% | 6 | 3 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-11-30 | MRK | long | 139 | 141.35 | 142.62 | $176.99 |
| 2026-11-30 | RBLX | short | 342 | 57.46 | 56.67 | $270.18 |
| 2026-11-30 | MU | long | 28 | 700.31 | 698.0 | -$64.58 |
| 2026-11-30 | SLB | short | 397 | 49.59 | 49.38 | $83.37 |
| 2026-11-30 | LULU | short | 189 | 103.67 | 102.26 | $266.49 |
| 2026-11-23 | INTC | long | 167 | 58.84 | 58.87 | $5.01 |
| 2026-11-23 | SPY | long | 13 | 723.83 | 723.81 | -$0.25 |
| 2026-11-23 | NVDA | long | 118 | 165.94 | 165.99 | $6.45 |
| 2026-11-23 | MU | short | 14 | 698.72 | 702.49 | -$52.78 |
| 2026-11-23 | AAPL | long | 28 | 350.62 | 350.75 | $3.77 |
| 2026-11-23 | PLTR | short | 125 | 158.4 | 158.25 | $19.05 |
| 2026-11-23 | TSLA | short | 75 | 386.63 | 387.66 | -$77.29 |
| 2026-11-23 | COIN | short | 92 | 107.65 | 108.24 | -$54.44 |
| 2026-11-23 | ORCL | short | 88 | 112.41 | 112.98 | -$50.03 |
| 2026-11-23 | AMZN | short | 38 | 256.07 | 255.43 | $24.21 |
