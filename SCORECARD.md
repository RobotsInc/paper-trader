# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 20 trading day(s)

**Trailing buy-and-hold SPY by 2.79 points.**

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -8.29% | -5.49% |
| Equity | $90,293.97 | $93,044.26 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$8,159.82 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$10,014.27 (-10.17%) |
| Trades | 152 |
| Win rate | 16% |
| Avg win / avg loss | $380.70 / -$147.12 |
| Profit factor | 0.51 |
| Max drawdown | -9.84% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 20 |
| Longs | 77 trades, -$8,257.60 |
| Shorts | 75 trades, -$908.84 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.083%** over 264 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.187%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 9 | +0.940 | +0.704 | 2/9 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-17 | -$769.33 | -0.84% | +1.79% | 1 | 0 |
| 2026-12-16 | $0.00 | +0.00% | +0.74% | 0 | 0 |
| 2026-12-15 | -$940.70 | -1.02% | -1.26% | 2 | 0 |
| 2026-12-14 | -$108.17 | -0.12% | -1.05% | 6 | 0 |
| 2026-12-11 | -$643.58 | -0.69% | +0.35% | 6 | 0 |
| 2026-12-10 | -$320.90 | -0.34% | -1.74% | 9 | 0 |
| 2026-12-09 | -$531.55 | -0.57% | -0.17% | 8 | 0 |
| 2026-12-08 | -$995.96 | -1.05% | +0.29% | 7 | 0 |
| 2026-12-07 | -$733.35 | -0.77% | -0.51% | 10 | 0 |
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-17 | ARM | long | 382 | 189.9 | 187.89 | -$769.33 |
| 2026-12-15 | ORCL | long | 750 | 108.97 | 108.28 | -$519.21 |
| 2026-12-15 | SPOT | long | 150 | 609.82 | 607.01 | -$421.49 |
| 2026-12-14 | RBLX | short | 254 | 72.45 | 70.36 | $530.86 |
| 2026-12-14 | LLY | short | 13 | 1359.31 | 1365.68 | -$82.82 |
| 2026-12-14 | GE | long | 53 | 343.6 | 341.01 | -$137.24 |
| 2026-12-14 | SHOP | long | 112 | 164.81 | 163.08 | -$193.69 |
| 2026-12-14 | AVGO | long | 50 | 364.83 | 361.64 | -$159.70 |
| 2026-12-14 | BMY | short | 343 | 54.02 | 54.81 | -$271.40 |
| 2026-12-11 | GME | long | 819 | 22.62 | 22.4 | -$180.18 |
| 2026-12-11 | OXY | short | 369 | 49.95 | 50.09 | -$53.43 |
| 2026-12-11 | GE | long | 54 | 343.82 | 342.0 | -$98.70 |
| 2026-12-11 | NET | short | 56 | 328.21 | 332.0 | -$212.40 |
| 2026-12-11 | SNOW | short | 67 | 273.29 | 275.27 | -$132.43 |
| 2026-12-11 | AAL | long | 1476 | 12.56 | 12.49 | -$103.32 |
