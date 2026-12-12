# Backtest: 2022-12-12 to 2026-12-11 (1004 trading days)

- Universe: the bot's core list (112 symbols traded), 1-minute bars from the `sip` feed.
- Costs: 5 bps per side on market and stop fills (targets fill at their limit) - about what live trading actually paid. Stress column: 8 bps per side.
- Bot filters applied: stops closer than 0.30% are skipped; paper-recipe entries are resting stop-limit orders at the range edge, skipped if the bar opens more than 0.25 stop-widths past it.
- **Train** = 2022-12-12 to 2025-08-13 (669 days). **Test** = 2025-08-14 to 2026-12-11 (335 days). Rule sets are ranked on train only; test is the honest check.
- Portfolio = the bot's real limits (0.5% risk/trade, 5 positions, 3 per side, 20%/position, 150% gross, one per group per side), starting at $100k. SPY buy & hold over the whole period: +76.8%.
- R = profit divided by the trade's initial risk (entry to stop). +0.10R/trade is a real edge; t-stat above ~2 means it's unlikely to be luck.

## Ranked by train-period Sharpe

| # | Rule set | Train Sharpe | Train return | **Test Sharpe** | **Test return** | Test avg R (net) | Test hit % | Trades/day | Avg stop distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | LIVE BOT: longs only, range >= 0.5 ATR · range middle stop · 2R target | 0.77 | +17.2% | **-0.33** | **-4.6%** | -0.034 | 40% | 3.0 | 1.15% |
| 2 | LIVE BOT: longs only, range >= 0.5 ATR · 10% ATR stop · hold to close (current bot) | 0.67 | +10.6% | **0.99** | **+12.6%** | +0.378 | 15% | 1.3 | 0.45% |
| 3 | LIVE BOT: longs only, range >= 0.5 ATR · range middle stop · hold to close | 0.45 | +11.5% | **0.20** | **+2.2%** | -0.025 | 37% | 3.0 | 1.15% |
| 4 | Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close | -0.60 | -18.3% | **0.60** | **+11.0%** | +0.038 | 18% | 6.9 | 0.48% |
| 5 | LIVE BOT: longs only, range >= 0.5 ATR · 10% ATR stop · 2R target | -1.19 | -7.1% | **-1.97** | **-7.1%** | -0.121 | 36% | 1.3 | 0.45% |
| 6 | Paper recipe (5-min, resting entry) · range middle stop · hold to close | -1.25 | -41.8% | **0.17** | **+2.0%** | -0.058 | 32% | 13.0 | 0.91% |
| 7 | Paper recipe (5-min, resting entry) · range middle stop · 2R target | -1.84 | -46.2% | **0.22** | **+2.9%** | -0.060 | 38% | 13.0 | 0.91% |
| 8 | Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | -2.02 | -26.5% | **-1.94** | **-16.4%** | -0.098 | 36% | 6.9 | 0.48% |

## How trades ended (whole period)

| Rule set | Trades | Win % | Avg R gross | Avg R net | Avg R (stress costs) | t-stat (net) | Hit stop | Hit target | Held to close | Max drawdown |
|---|---|---|---|---|---|---|---|---|---|---|
| LIVE BOT: longs only, range >= 0.5 ATR · range middle stop · 2R target | 2969 | 40% | +0.087 | -0.009 | -0.067 | -0.36 | 53% | 26% | 21% | -14.8% |
| LIVE BOT: longs only, range >= 0.5 ATR · 10% ATR stop · hold to close | 1267 | 15% | +0.475 | +0.235 | +0.092 | 1.59 | 84% | 0% | 16% | -6.3% |
| LIVE BOT: longs only, range >= 0.5 ATR · range middle stop · hold to close | 2969 | 36% | +0.091 | -0.020 | -0.086 | -0.66 | 56% | 0% | 44% | -12.9% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close | 6968 | 17% | +0.198 | -0.031 | -0.167 | -0.73 | 83% | 0% | 17% | -29.8% |
| LIVE BOT: longs only, range >= 0.5 ATR · 10% ATR stop · 2R target | 1267 | 36% | +0.066 | -0.130 | -0.248 | -3.10 | 64% | 35% | 0% | -13.6% |
| Paper recipe (5-min, resting entry) · range middle stop · hold to close | 13062 | 31% | +0.083 | -0.064 | -0.152 | -3.81 | 64% | 0% | 36% | -46.7% |
| Paper recipe (5-min, resting entry) · range middle stop · 2R target | 13062 | 37% | +0.053 | -0.071 | -0.146 | -5.88 | 59% | 29% | 12% | -52.2% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | 6968 | 36% | +0.089 | -0.098 | -0.210 | -5.44 | 63% | 36% | 0% | -38.9% |

![Equity](equity.png)

Limits: core list only (no historical top-mover lists), 1-minute bars, no dynamic correlation guard or daily loss limit. "Half off at 2R" trades that hit the target count in neither the stop nor the target column. Files: `results.csv`, `trades.csv.gz`.
