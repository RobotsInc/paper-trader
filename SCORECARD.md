# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 16 trading day(s)

**Beating buy-and-hold SPY by 0.67 points.** Only 16 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -6.43% | -7.09% |
| Equity | $92,127.75 | $91,468.67 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$6,326.04 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$7,968.05 (-8.09%) |
| Trades | 143 |
| Win rate | 17% |
| Avg win / avg loss | $374.44 / -$135.54 |
| Profit factor | 0.56 |
| Max drawdown | -8.01% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 16 |
| Longs | 71 trades, -$6,056.94 |
| Shorts | 72 trades, -$1,085.48 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.084%** over 248 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.247%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 6 | +1.910 | +1.620 | 2/6 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-11 | -$643.58 | -0.69% | +0.35% | 6 | 0 |
| 2026-12-10 | -$320.90 | -0.34% | -1.74% | 9 | 0 |
| 2026-12-09 | -$531.55 | -0.57% | -0.17% | 8 | 0 |
| 2026-12-08 | -$995.96 | -1.05% | +0.29% | 7 | 0 |
| 2026-12-07 | -$733.35 | -0.77% | -0.51% | 10 | 0 |
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-11 | GME | long | 819 | 22.62 | 22.4 | -$180.18 |
| 2026-12-11 | OXY | short | 369 | 49.95 | 50.09 | -$53.43 |
| 2026-12-11 | GE | long | 54 | 343.82 | 342.0 | -$98.70 |
| 2026-12-11 | NET | short | 56 | 328.21 | 332.0 | -$212.40 |
| 2026-12-11 | SNOW | short | 67 | 273.29 | 275.27 | -$132.43 |
| 2026-12-11 | AAL | long | 1476 | 12.56 | 12.49 | -$103.32 |
| 2026-12-10 | NET | short | 53 | 345.54 | 348.83 | -$174.37 |
| 2026-12-10 | ADBE | long | 90 | 205.11 | 204.23 | -$79.59 |
| 2026-12-10 | SOFI | short | 1407 | 13.21 | 12.78 | $605.29 |
| 2026-12-10 | PLTR | long | 98 | 190.74 | 189.24 | -$147.51 |
| 2026-12-10 | LULU | long | 189 | 98.53 | 97.76 | -$145.71 |
| 2026-12-10 | CAT | short | 34 | 548.13 | 550.22 | -$71.08 |
| 2026-12-10 | RIVN | long | 1680 | 11.09 | 11.01 | -$130.38 |
| 2026-12-10 | AVGO | long | 55 | 335.06 | 333.58 | -$81.37 |
| 2026-12-10 | GM | short | 229 | 81.12 | 81.54 | -$96.18 |
