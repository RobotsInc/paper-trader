# Backtest: 2022-12-12 to 2026-12-10 (1003 trading days)

- Universe: the bot's core list (112 symbols traded), 1-minute bars from the `sip` feed.
- Costs: 5 bps per side on market and stop fills (targets fill at their limit) - about what live trading actually paid. Stress column: 8 bps per side.
- Bot filters applied: stops closer than 0.30% are skipped; paper-recipe entries are resting stop-limit orders at the range edge, skipped if the bar opens more than 0.25 stop-widths past it.
- **Train** = 2022-12-12 to 2025-08-12 (668 days). **Test** = 2025-08-13 to 2026-12-10 (335 days). Rule sets are ranked on train only; test is the honest check.
- Portfolio = the bot's real limits (0.5% risk/trade, 5 positions, 3 per side, 20%/position, 150% gross, one per group per side), starting at $100k. SPY buy & hold over the whole period: +76.3%.
- R = profit divided by the trade's initial risk (entry to stop). +0.10R/trade is a real edge; t-stat above ~2 means it's unlikely to be luck.

## Ranked by train-period Sharpe

| # | Rule set | Train Sharpe | Train return | **Test Sharpe** | **Test return** | Test avg R (net) | Test hit % | Trades/day | Avg stop distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close (current bot = paper recipe) | -0.60 | -18.1% | **0.63** | **+11.7%** | +0.040 | 18% | 6.9 | 0.48% |
| 2 | Paper recipe (5-min, resting entry) · range middle stop · hold to close | -1.25 | -41.7% | **0.17** | **+1.9%** | -0.056 | 32% | 13.0 | 0.91% |
| 3 | Paper recipe (5-min, resting entry) · range middle stop · 2R target | -1.83 | -46.0% | **0.21** | **+2.6%** | -0.058 | 38% | 13.0 | 0.91% |
| 4 | Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | -2.04 | -26.6% | **-1.86** | **-15.8%** | -0.096 | 36% | 6.9 | 0.48% |

## How trades ended (whole period)

| Rule set | Trades | Win % | Avg R gross | Avg R net | Avg R (stress costs) | t-stat (net) | Hit stop | Hit target | Held to close | Max drawdown |
|---|---|---|---|---|---|---|---|---|---|---|
| Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close | 6959 | 17% | +0.198 | -0.030 | -0.167 | -0.71 | 83% | 0% | 17% | -29.8% |
| Paper recipe (5-min, resting entry) · range middle stop · hold to close | 13048 | 31% | +0.083 | -0.064 | -0.152 | -3.80 | 64% | 0% | 36% | -46.7% |
| Paper recipe (5-min, resting entry) · range middle stop · 2R target | 13048 | 37% | +0.053 | -0.071 | -0.146 | -5.85 | 59% | 29% | 12% | -52.2% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | 6959 | 36% | +0.090 | -0.097 | -0.209 | -5.40 | 63% | 36% | 0% | -38.9% |

![Equity](equity.png)

Limits: core list only (no historical top-mover lists), 1-minute bars, no dynamic correlation guard or daily loss limit. "Half off at 2R" trades that hit the target count in neither the stop nor the target column. Files: `results.csv`, `trades.csv.gz`.
