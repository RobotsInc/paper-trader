# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 11 trading day(s)

**Beating buy-and-hold SPY by 0.99 points.** Only 11 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -3.13% | -4.12% |
| Equity | $95,374.64 | $94,399.40 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$3,079.15 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$4,272.14 (-4.34%) |
| Trades | 103 |
| Win rate | 21% |
| Avg win / avg loss | $358.39 / -$130.19 |
| Profit factor | 0.75 |
| Max drawdown | -4.76% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 11 |
| Longs | 51 trades, -$4,152.17 |
| Shorts | 52 trades, $1,491.37 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.077%** over 186 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.247%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 5 | +2.491 | +2.174 | 2/5 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |
| 2026-11-20 | -$1,443.03 | -1.44% | -2.81% | 16 | 0 |
| 2026-11-19 | $916.84 | +0.92% | -2.80% | 9 | 1 |
| 2026-11-18 | -$198.80 | -0.20% | -0.38% | 8 | 0 |
| 2026-11-17 | $882.79 | +0.90% | -1.03% | 8 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-04 | USO | long | 138 | 137.9 | 138.42 | $71.76 |
| 2026-12-04 | SNOW | long | 64 | 296.95 | 294.94 | -$128.64 |
| 2026-12-04 | TTD | long | 1177 | 16.28 | 16.15 | -$152.77 |
| 2026-12-04 | ARM | short | 119 | 160.08 | 162.47 | -$283.86 |
| 2026-12-04 | MSFT | short | 42 | 454.22 | 455.99 | -$74.34 |
| 2026-12-04 | NET | long | 51 | 378.0 | 375.22 | -$141.67 |
| 2026-12-04 | ADBE | long | 85 | 224.79 | 223.59 | -$102.14 |
| 2026-12-04 | RBLX | long | 330 | 58.42 | 57.84 | -$192.45 |
| 2026-12-03 | NET | long | 51 | 378.49 | 375.74 | -$140.31 |
| 2026-12-03 | QBTS | long | 1854 | 10.44 | 10.33 | -$220.14 |
| 2026-12-03 | RGTI | long | 1700 | 11.4 | 11.33 | -$127.09 |
| 2026-12-03 | IONQ | long | 599 | 32.52 | 32.18 | -$202.35 |
| 2026-12-03 | AMGN | short | 40 | 480.48 | 482.11 | -$65.43 |
| 2026-12-03 | CRM | long | 112 | 172.75 | 171.5 | -$139.69 |
| 2026-12-03 | SNOW | short | 68 | 285.27 | 287.66 | -$162.99 |
