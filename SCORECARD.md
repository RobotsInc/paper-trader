# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 14 trading day(s)

**Trailing buy-and-hold SPY by 0.45 points.** Only 14 trading day(s) so far - too early to judge (wait for 20+).

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -5.44% | -4.99% |
| Equity | $93,098.80 | $93,540.93 |

## Stats

| Metric | Value |
|---|---|
| Total P&L | -$5,354.99 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$6,830.63 (-6.94%) |
| Trades | 128 |
| Win rate | 18% |
| Avg win / avg loss | $364.40 / -$137.36 |
| Profit factor | 0.58 |
| Max drawdown | -7.04% |
| Best / worst day | $916.84 / -$1,995.29 |
| Green days | 5 of 14 |
| Longs | 63 trades, -$5,090.18 |
| Shorts | 65 trades, -$950.88 |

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
| 2026-12-09 | -$531.55 | -0.57% | -0.17% | 8 | 0 |
| 2026-12-08 | -$995.96 | -1.05% | +0.29% | 7 | 0 |
| 2026-12-07 | -$733.35 | -0.77% | -0.51% | 10 | 0 |
| 2026-12-04 | -$1,004.11 | -1.04% | -0.85% | 8 | 0 |
| 2026-12-03 | -$1,995.29 | -2.03% | +0.73% | 12 | 0 |
| 2026-12-02 | -$941.89 | -0.95% | +0.29% | 7 | 0 |
| 2026-12-01 | $68.16 | +0.07% | +0.58% | 5 | 1 |
| 2026-11-30 | $732.45 | +0.74% | +0.41% | 5 | 0 |
| 2026-11-23 | -$164.49 | -0.17% | -0.24% | 17 | 2 |
| 2026-11-20 | -$1,443.03 | -1.44% | -2.81% | 16 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-09 | NU | long | 1446 | 12.99 | 12.93 | -$86.76 |
| 2026-12-09 | COIN | long | 173 | 107.63 | 106.8 | -$143.92 |
| 2026-12-09 | ADBE | short | 88 | 212.02 | 212.99 | -$85.36 |
| 2026-12-09 | RBLX | long | 270 | 69.17 | 68.73 | -$118.55 |
| 2026-12-09 | PLAB | short | 917 | 20.3 | 20.63 | -$301.67 |
| 2026-12-09 | RIVN | short | 1616 | 11.55 | 11.65 | -$154.24 |
| 2026-12-09 | MU | long | 26 | 699.85 | 718.95 | $496.63 |
| 2026-12-09 | LULU | short | 202 | 92.42 | 93.1 | -$137.68 |
| 2026-12-08 | NOW | long | 223 | 84.99 | 84.45 | -$120.42 |
| 2026-12-08 | T | long | 854 | 22.13 | 22.05 | -$67.32 |
| 2026-12-08 | SPOT | long | 29 | 643.85 | 640.96 | -$83.73 |
| 2026-12-08 | XBI | short | 119 | 158.6 | 159.29 | -$81.82 |
| 2026-12-08 | LULU | long | 196 | 96.76 | 95.91 | -$165.96 |
| 2026-12-08 | ORCL | long | 193 | 97.91 | 96.97 | -$181.30 |
| 2026-12-08 | COGT | short | 744 | 25.39 | 25.72 | -$245.72 |
