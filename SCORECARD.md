# Paper Trader Scorecard

_Simulated money only. Updated automatically after each trading day. Live view: the dashboard link in the README._

Since 2026-11-16 - 27 trading day(s)

**Trailing buy-and-hold SPY by 6.77 points.**

| | Bot | Buy & hold SPY (same stretches) |
|---|---|---|
| Return | -9.34% | -2.58% |
| Equity | $89,256.33 | $95,918.33 |

## Current rules (longs only + wide opening range, trading since 12/15)

10 trading day(s), **8 of ~100 trades** needed before the keep/retire call (README decision rule). Don't re-tune before then.

| Metric | Value |
|---|---|
| P&L | -$2,751.23 (-2.99%) vs S&P +5.47% over the same days |
| Trades / won | 8 / 1 (12%) |
| Avg trade after costs (5 bps/side, the rule's test) | -$417.45 |

## Stats (all days)

| Metric | Value |
|---|---|
| Total P&L | -$9,197.46 |
| P&L after est. slippage (3 bps/side, what real money might see) | -$11,264.15 (-11.44%) |
| Trades | 157 |
| Win rate | 17% |
| Avg win / avg loss | $419.45 / -$161.09 |
| Profit factor | 0.52 |
| Max drawdown | -10.87% |
| Best / worst day | $1,388.16 / -$1,995.29 |
| Green days | 6 of 27 |
| Longs | 82 trades, -$9,288.56 |
| Shorts | 75 trades, -$908.84 |

## Is the AI news filter helping?

The AI blocked 9 trade(s) the rules wanted. Simulated outcome of those trades: $824.67 -> the filter has **cost $824.67 in missed profit**.

## Small-cap experiment ($5-$10 stocks: tracked, not traded)

Real bid-ask spread at signal time, main list: median **0.083%** over 271 signals (the backtest assumed 0.06% round trip).
Real spread, small caps: median **0.186%**.

| | Signals | Avg R before costs | Avg R after the spread | Won (after spread) |
|---|---|---|---|---|
| $5-$10 stocks | 13 | +0.884 | +0.642 | 3/13 |

R = profit as a multiple of the risk to the stop. Positive after the spread over 50+ signals would justify trading this tier; until then it's just watched.

![Equity vs SPY](data/equity.png)

## Recent days

| Date | P&L | Bot % | SPY % | Trades | AI blocked |
|---|---|---|---|---|---|
| 2026-12-29 | -$1,103.35 | -1.22% | -0.20% | 2 | 0 |
| 2026-12-28 | -$507.65 | -0.56% | +0.24% | 1 | 0 |
| 2026-12-24 | $0.00 | +0.00% | +0.46% | 0 | 0 |
| 2026-12-23 | -$808.12 | -0.88% | +0.62% | 1 | 0 |
| 2026-12-22 | $0.00 | +0.00% | -0.11% | 0 | 0 |
| 2026-12-21 | $0.00 | +0.00% | -0.04% | 0 | 0 |
| 2026-12-18 | $1,388.16 | +1.54% | +1.39% | 1 | 0 |
| 2026-12-17 | -$769.33 | -0.84% | +1.79% | 1 | 0 |
| 2026-12-16 | $0.00 | +0.00% | +0.74% | 0 | 0 |
| 2026-12-15 | -$940.70 | -1.02% | -1.26% | 2 | 0 |

## Recent trades

| Date | Symbol | Side | Qty | Entry | Exit | P&L |
|---|---|---|---|---|---|---|
| 2026-12-29 | IONQ | long | 1673 | 33.97 | 33.66 | -$514.87 |
| 2026-12-29 | RGTI | long | 4302 | 11.25 | 11.11 | -$588.48 |
| 2026-12-28 | TGT | long | 554 | 163.9 | 162.99 | -$507.65 |
| 2026-12-23 | MP | long | 1527 | 44.46 | 43.93 | -$808.12 |
| 2026-12-18 | CCL | long | 2892 | 31.24 | 31.72 | $1,388.16 |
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
