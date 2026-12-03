# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 10 trading day(s)

**Beating buy-and-hold SPY by 0.63 points.** Only 10 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -2.10% | -2.73% |
| Equity | $96,383.58 | $95,762.32 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$2,070.21 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$3,171.50 (-3.22%) |
| Trades | 95 |
| Win rate | 22% |
| Avg win / avg loss | $372.04 / -$127.97 |
| Profit factor | 0.83 |
| Max drawdown | -3.76% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 10 |
| Longs | 45 trades, -$3,506.26 |
| Shorts | 50 trades, $1,849.57 |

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
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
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
| 2026-12-03 | NET | long | 51 | 378.49 | 375.74 | -$140.31 |
| 2026-12-03 | QBTS | long | 1854 | 10.44 | 10.33 | -$220.14 |
| 2026-12-03 | RGTI | long | 1700 | 11.4 | 11.33 | -$127.09 |
| 2026-12-03 | IONQ | long | 599 | 32.52 | 32.18 | -$202.35 |
| 2026-12-03 | AMGN | short | 40 | 480.48 | 482.11 | -$65.43 |
| 2026-12-03 | CRM | long | 112 | 172.75 | 171.5 | -$139.69 |
| 2026-12-03 | SNOW | short | 68 | 285.27 | 287.66 | -$162.99 |
| 2026-12-03 | MSTR | short | 275 | 70.71 | 71.88 | -$321.75 |
| 2026-12-03 | MRNA | short | 81 | 241.65 | 243.59 | -$157.14 |
| 2026-12-03 | WFC | long | 245 | 80.32 | 80.01 | -$75.95 |
| 2026-12-03 | TXN | long | 68 | 289.35 | 287.09 | -$153.68 |
| 2026-12-03 | COIN | long | 199 | 98.95 | 97.8 | -$228.77 |
| 2026-12-02 | SLB | short | 401 | 49.02 | 49.2 | -$72.18 |
| 2026-12-02 | MRVL | long | 131 | 151.28 | 150.01 | -$166.20 |
| 2026-12-02 | C | long | 165 | 120.09 | 119.6 | -$80.85 |
