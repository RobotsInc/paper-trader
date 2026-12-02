# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 9 trading day(s)

**Beating buy-and-hold SPY by 2.45 points.** Only 9 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -0.07% | -2.52% |
| Equity | $98,381.73 | $95,973.70 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$72.06 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$1,033.39 (-1.05%) |
| Trades | 83 |
| Win rate | 25% |
| Avg win / avg loss | $372.04 / -$120.55 |
| Profit factor | 1.05 |
| Max drawdown | -1.76% |
| Best / worst day | $916.84 / -$1,443.03 |
| Green days | 5 of 9 |
| Longs | 37 trades, -$2,218.28 |
| Shorts | 46 trades, $2,556.88 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.074%** over 157 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.376%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 3 | +4.819 | +4.416 | 2/3 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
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
| 2026-12-02 | SLB | short | 401 | 49.02 | 49.2 | -$72.18 |
| 2026-12-02 | MRVL | long | 131 | 151.28 | 150.01 | -$166.20 |
| 2026-12-02 | C | long | 165 | 120.09 | 119.6 | -$80.85 |
| 2026-12-02 | APP | short | 46 | 423.21 | 427.0 | -$174.34 |
| 2026-12-02 | PINS | short | 925 | 21.42 | 21.57 | -$138.75 |
| 2026-12-02 | TTD | long | 1327 | 14.97 | 14.86 | -$151.69 |
| 2026-12-02 | AFRM | short | 305 | 64.89 | 65.41 | -$157.88 |
| 2026-12-01 | C | long | 165 | 120.1 | 119.81 | -$48.13 |
| 2026-12-01 | DE | short | 30 | 652.57 | 656.42 | -$115.50 |
| 2026-12-01 | PLTR | long | 112 | 176.18 | 180.96 | $535.23 |
| 2026-12-01 | MSTR | long | 229 | 86.57 | 85.6 | -$222.80 |
| 2026-12-01 | USO | long | 138 | 143.45 | 142.87 | -$80.64 |
| 2026-11-30 | MRK | long | 139 | 141.35 | 142.62 | $176.99 |
| 2026-11-30 | RBLX | short | 342 | 57.46 | 56.67 | $270.18 |
| 2026-11-30 | MU | long | 28 | 700.31 | 698.0 | -$64.58 |
