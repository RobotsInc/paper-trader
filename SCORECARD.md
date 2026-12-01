# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 8 trading day(s)

**Beating buy-and-hold SPY by 3.44 points.** Only 8 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | +0.89% | -2.56% |
| Equity | $99,325.67 | $95,938.04 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | $871.88 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$6.46 (-0.01%) |
| Trades | 76 |
| Win rate | 28% |
| Avg win / avg loss | $372.04 / -$118.77 |
| Profit factor | 1.20 |
| Max drawdown | -1.62% |
| Best / worst day | $916.84 / -$1,443.03 |
| Green days | 5 of 8 |
| Longs | 34 trades, -$1,819.54 |
| Shorts | 42 trades, $3,100.03 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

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
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |
| 2026-11-20 | -$1,443.03 | -1.44% | -2.81% | 16 | 0 |
| 2026-11-19 | $916.84 | +0.92% | -2.80% | 9 | 1 |
| 2026-11-18 | -$198.80 | -0.20% | -0.38% | 8 | 0 |
| 2026-11-17 | $882.79 | +0.90% | -1.03% | 8 | 0 |
| 2026-11-16 | $100.00 | +0.10% | -1.43% | 8 | 5 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-01 | C | long | 165 | 120.1 | 119.81 | -$48.13 |
| 2026-12-01 | DE | short | 30 | 652.57 | 656.42 | -$115.50 |
| 2026-12-01 | PLTR | long | 112 | 176.18 | 180.96 | $535.23 |
| 2026-12-01 | MSTR | long | 229 | 86.57 | 85.6 | -$222.80 |
| 2026-12-01 | USO | long | 138 | 143.45 | 142.87 | -$80.64 |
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
