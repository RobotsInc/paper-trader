# Backtest: 2025-12-10 to 2026-12-10 (252 trading days)

- Universe: the bot's core list (109 symbols traded), 1-minute bars from the `sip` feed.
- Costs: 5 bps per side on market and stop fills (targets fill at their limit) - about what live trading actually paid. Stress column: 8 bps per side.
- Bot filters applied: stops closer than 0.30% are skipped; paper-recipe entries are resting stop-limit orders at the range edge, skipped if the bar opens more than 0.25 stop-widths past it.
- **Train** = 2025-12-10 to 2026-08-12 (168 days). **Test** = 2026-08-13 to 2026-12-10 (84 days). Rule sets are ranked on train only; test is the honest check.
- Portfolio = the bot's real limits (0.5% risk/trade, 5 positions, 3 per side, 20%/position, 150% gross, one per group per side), starting at $100k. SPY buy & hold over the whole period: +2.3%.
- R = profit divided by the trade's initial risk (entry to stop). +0.10R/trade is a real edge; t-stat above ~2 means it's unlikely to be luck.

## Ranked by train-period Sharpe

| # | Rule set | Train Sharpe | Train return | **Test Sharpe** | **Test return** | Test avg R (net) | Test hit % | Trades/day | Avg stop distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close (current bot = paper recipe) | 1.73 | +17.2% | **-0.49** | **-3.7%** | +0.018 | 18% | 9.0 | 0.50% |
| 2 | Paper recipe (5-min, resting entry) · 10% ATR stop · breakeven at 1R | 1.20 | +10.1% | **-0.93** | **-5.6%** | +0.012 | 9% | 9.0 | 0.50% |
| 3 | Paper recipe (5-min, resting entry) · range middle stop · breakeven at 1R | 0.84 | +8.2% | **0.44** | **+2.3%** | -0.063 | 24% | 13.9 | 1.02% |
| 4 | Paper recipe (5-min, resting entry) · range middle stop · lock 33% after 2R | 0.77 | +7.9% | **0.76** | **+4.4%** | -0.058 | 38% | 13.9 | 1.02% |
| 5 | Paper recipe (5-min, resting entry) · 10% ATR stop · lock 33% after 2R | 0.72 | +5.5% | **-3.28** | **-9.6%** | -0.108 | 36% | 9.0 | 0.50% |
| 6 | Paper recipe (5-min, resting entry) · 25% ATR stop · lock 67% after 3R | 0.68 | +6.6% | **-2.40** | **-11.8%** | -0.139 | 33% | 15.4 | 0.97% |
| 7 | Paper recipe (5-min, resting entry) · range middle stop · hold to close | 0.61 | +6.1% | **0.23** | **+0.9%** | -0.090 | 32% | 13.9 | 1.02% |
| 8 | Paper recipe (5-min, resting entry) · range middle stop · 2R target | 0.60 | +5.4% | **0.84** | **+3.8%** | -0.066 | 38% | 13.9 | 1.02% |
| 9 | Paper recipe (5-min, resting entry) · 10% ATR stop · half off at 2R | 0.43 | +2.5% | **-0.83** | **-3.4%** | -0.028 | 37% | 9.0 | 0.50% |
| 10 | Paper recipe (5-min, resting entry) · range middle stop · half off at 2R | 0.42 | +3.5% | **0.47** | **+2.2%** | -0.078 | 38% | 13.9 | 1.02% |
| 11 | Paper recipe (5-min, resting entry) · 25% ATR stop · hold to close | 0.41 | +3.7% | **-1.19** | **-8.7%** | -0.097 | 33% | 15.4 | 0.97% |
| 12 | Paper recipe (5-min, resting entry) · 25% ATR stop · 2R target | 0.39 | +3.0% | **-2.66** | **-11.3%** | -0.143 | 36% | 15.4 | 0.97% |
| 13 | Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 3R | 0.29 | +2.3% | **-0.15** | **-1.2%** | -0.100 | 34% | 13.9 | 1.02% |
| 14 | Paper recipe (5-min, resting entry) · 25% ATR stop · half off at 2R | 0.25 | +1.7% | **-2.14** | **-10.9%** | -0.120 | 36% | 15.4 | 0.97% |
| 15 | Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 3R | 0.23 | +1.6% | **-2.73** | **-13.5%** | -0.141 | 33% | 15.4 | 0.97% |
| 16 | Paper recipe (5-min, resting entry) · 25% ATR stop · +2% target | 0.22 | +1.3% | **-2.73** | **-11.4%** | -0.110 | 37% | 15.4 | 0.97% |
| 17 | Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 2R | 0.19 | +1.2% | **0.52** | **+2.3%** | -0.072 | 38% | 13.9 | 1.02% |
| 18 | Paper recipe (5-min, resting entry) · range middle stop · +2% target | 0.19 | +1.1% | **0.18** | **+0.5%** | -0.069 | 37% | 13.9 | 1.02% |
| 19 | Paper recipe (5-min, resting entry) · range middle stop · lock 67% after 3R | 0.10 | +0.2% | **0.34** | **+1.4%** | -0.101 | 34% | 13.9 | 1.02% |
| 20 | Paper recipe (5-min, resting entry) · range middle stop · +3% target | 0.08 | +0.1% | **0.22** | **+0.7%** | -0.088 | 33% | 13.9 | 1.02% |
| 21 | Paper recipe (5-min, resting entry) · 25% ATR stop · lock 33% after 2R | 0.02 | -0.6% | **-3.62** | **-16.3%** | -0.152 | 36% | 15.4 | 0.97% |
| 22 | 5-min range · range middle stop · hold to close | -0.01 | -1.0% | **-1.62** | **-9.3%** | -0.125 | 30% | 35.5 | 0.82% |
| 23 | Paper recipe (5-min, resting entry) · 25% ATR stop · breakeven at 1R | -0.12 | -2.0% | **-1.42** | **-9.4%** | -0.111 | 22% | 15.4 | 0.97% |
| 24 | Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 2R | -0.12 | -2.0% | **-3.95** | **-16.1%** | -0.161 | 36% | 15.4 | 0.97% |
| 25 | Paper recipe (5-min, resting entry) · 10% ATR stop · +3% target | -0.25 | -2.2% | **-1.77** | **-6.6%** | -0.124 | 19% | 9.0 | 0.50% |
| 26 | Paper recipe (5-min, resting entry) · range middle stop · 1R trailing stop | -0.26 | -2.9% | **0.38** | **+1.4%** | -0.072 | 46% | 13.9 | 1.02% |
| 27 | Paper recipe (5-min, resting entry) · 25% ATR stop · +3% target | -0.38 | -4.3% | **-2.74** | **-12.5%** | -0.123 | 34% | 15.4 | 0.97% |
| 28 | Paper recipe (5-min, resting entry) · 25% ATR stop · 1R trailing stop | -0.43 | -4.3% | **-2.37** | **-9.3%** | -0.132 | 44% | 15.4 | 0.97% |
| 29 | 15-min range · range middle stop · 2R target (original rules) | -0.64 | -5.4% | **-4.40** | **-16.3%** | -0.134 | 37% | 36.0 | 0.97% |
| 30 | Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 1R | -0.70 | -5.7% | **-0.06** | **-0.5%** | -0.075 | 51% | 13.9 | 1.02% |
| 31 | 5-min range · 10% ATR stop · hold to close | -0.73 | -7.9% | **-1.25** | **-7.0%** | -0.144 | 17% | 23.3 | 0.51% |
| 32 | 5-min range · range middle stop · 2R target | -0.98 | -8.6% | **-2.27** | **-9.7%** | -0.093 | 37% | 35.5 | 0.82% |
| 33 | Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 3R | -1.02 | -7.6% | **-2.99** | **-9.2%** | -0.136 | 28% | 9.0 | 0.50% |
| 34 | Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 2R | -1.42 | -8.4% | **-2.37** | **-6.9%** | -0.082 | 36% | 9.0 | 0.50% |
| 35 | 5-min range · 25% ATR stop · hold to close | -1.48 | -14.4% | **-0.02** | **-0.5%** | -0.095 | 35% | 39.1 | 0.98% |
| 36 | Paper recipe (5-min, resting entry) · 10% ATR stop · +2% target | -1.55 | -9.9% | **-1.50** | **-5.0%** | -0.115 | 22% | 9.0 | 0.50% |
| 37 | Paper recipe (5-min, resting entry) · 10% ATR stop · lock 67% after 3R | -1.64 | -10.4% | **-1.42** | **-4.5%** | -0.096 | 28% | 9.0 | 0.50% |
| 38 | 15-min range · range middle stop · hold to close | -1.65 | -12.9% | **-4.75** | **-18.2%** | -0.146 | 34% | 36.0 | 0.97% |
| 39 | Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 1R | -1.76 | -14.3% | **-1.60** | **-6.8%** | -0.108 | 49% | 15.4 | 0.97% |
| 40 | 15-min range · 25% ATR stop · 2R target | -2.02 | -14.8% | **-4.78** | **-18.1%** | -0.147 | 37% | 37.6 | 0.97% |
| 41 | Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | -2.05 | -9.5% | **-1.31** | **-3.3%** | -0.073 | 37% | 9.0 | 0.50% |
| 42 | 15-min range · 25% ATR stop · hold to close | -2.18 | -16.4% | **-3.62** | **-15.7%** | -0.114 | 36% | 37.6 | 0.97% |
| 43 | Paper recipe (5-min, resting entry) · range middle stop · +1% target | -2.34 | -14.6% | **-0.64** | **-2.4%** | -0.074 | 49% | 13.9 | 1.02% |
| 44 | 15-min range · 10% ATR stop · hold to close | -2.49 | -21.8% | **-4.13** | **-17.7%** | -0.213 | 19% | 22.4 | 0.50% |
| 45 | 5-min range · 25% ATR stop · 2R target | -2.70 | -21.4% | **-1.34** | **-5.8%** | -0.109 | 38% | 39.1 | 0.98% |
| 46 | Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 1R | -2.84 | -12.3% | **-3.18** | **-7.3%** | -0.081 | 49% | 9.0 | 0.50% |
| 47 | Paper recipe (5-min, resting entry) · 25% ATR stop · +1% target | -2.87 | -17.6% | **-2.40** | **-7.2%** | -0.110 | 48% | 15.4 | 0.97% |
| 48 | Paper recipe (5-min, resting entry) · 10% ATR stop · +1% target | -3.04 | -12.3% | **-1.28** | **-3.2%** | -0.062 | 37% | 9.0 | 0.50% |
| 49 | Paper recipe (5-min, resting entry) · 10% ATR stop · 1R trailing stop | -3.78 | -15.4% | **-2.42** | **-5.7%** | -0.078 | 43% | 9.0 | 0.50% |
| 50 | Paper recipe (5-min, resting entry) · range middle stop · +0.5% target | -3.99 | -18.5% | **-3.38** | **-8.3%** | -0.072 | 64% | 13.9 | 1.02% |
| 51 | Paper recipe (5-min, resting entry) · 25% ATR stop · +0.5% target | -4.32 | -19.1% | **-5.07** | **-10.8%** | -0.097 | 62% | 15.4 | 0.97% |
| 52 | 5-min range · 10% ATR stop · 2R target | -4.39 | -23.7% | **-3.39** | **-9.1%** | -0.112 | 35% | 23.3 | 0.51% |
| 53 | 15-min range · 10% ATR stop · 2R target | -4.39 | -23.4% | **-6.71** | **-18.1%** | -0.210 | 33% | 22.4 | 0.50% |
| 54 | Paper recipe (5-min, resting entry) · 10% ATR stop · +0.5% target | -5.63 | -16.9% | **-2.78** | **-5.0%** | -0.070 | 53% | 9.0 | 0.50% |

## How trades ended (whole period)

| Rule set | Trades | Win % | Avg R gross | Avg R net | Avg R (stress costs) | t-stat (net) | Hit stop | Hit target | Held to close | Max drawdown |
|---|---|---|---|---|---|---|---|---|---|---|
| Paper recipe (5-min, resting entry) · 10% ATR stop · hold to close | 2274 | 18% | +0.251 | +0.032 | -0.100 | 0.37 | 81% | 0% | 19% | -9.8% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · breakeven at 1R | 2274 | 10% | +0.197 | -0.023 | -0.154 | -0.30 | 90% | 0% | 10% | -12.2% |
| Paper recipe (5-min, resting entry) · range middle stop · breakeven at 1R | 3500 | 24% | +0.084 | -0.048 | -0.127 | -1.74 | 74% | 0% | 26% | -13.0% |
| Paper recipe (5-min, resting entry) · range middle stop · lock 33% after 2R | 3500 | 38% | +0.075 | -0.057 | -0.136 | -2.03 | 73% | 0% | 27% | -9.9% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · lock 33% after 2R | 2274 | 36% | +0.160 | -0.059 | -0.191 | -1.21 | 94% | 0% | 6% | -14.0% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · lock 67% after 3R | 3871 | 34% | +0.041 | -0.087 | -0.164 | -3.41 | 73% | 0% | 27% | -19.5% |
| Paper recipe (5-min, resting entry) · range middle stop · hold to close | 3500 | 33% | +0.084 | -0.048 | -0.127 | -1.53 | 63% | 0% | 37% | -12.5% |
| Paper recipe (5-min, resting entry) · range middle stop · 2R target | 3500 | 38% | +0.056 | -0.056 | -0.123 | -2.42 | 58% | 29% | 14% | -8.6% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · half off at 2R | 2274 | 36% | +0.168 | -0.031 | -0.151 | -0.62 | 64% | 0% | 0% | -8.0% |
| Paper recipe (5-min, resting entry) · range middle stop · half off at 2R | 3500 | 38% | +0.070 | -0.052 | -0.125 | -2.04 | 58% | 0% | 14% | -9.6% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · hold to close | 3871 | 33% | +0.055 | -0.073 | -0.150 | -2.42 | 63% | 0% | 37% | -16.8% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · 2R target | 3871 | 37% | +0.014 | -0.096 | -0.163 | -4.41 | 59% | 27% | 13% | -20.3% |
| Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 3R | 3500 | 34% | +0.061 | -0.071 | -0.151 | -2.53 | 71% | 0% | 29% | -11.7% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · half off at 2R | 3871 | 37% | +0.035 | -0.085 | -0.156 | -3.48 | 59% | 0% | 13% | -17.6% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 3R | 3871 | 34% | +0.041 | -0.087 | -0.164 | -3.30 | 69% | 0% | 31% | -21.5% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · +2% target | 3871 | 37% | +0.036 | -0.080 | -0.150 | -3.46 | 59% | 25% | 16% | -18.5% |
| Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 2R | 3500 | 38% | +0.061 | -0.071 | -0.150 | -2.75 | 78% | 0% | 22% | -11.4% |
| Paper recipe (5-min, resting entry) · range middle stop · +2% target | 3500 | 38% | +0.071 | -0.048 | -0.119 | -1.84 | 59% | 27% | 14% | -7.8% |
| Paper recipe (5-min, resting entry) · range middle stop · lock 67% after 3R | 3500 | 34% | +0.060 | -0.072 | -0.151 | -2.65 | 74% | 0% | 26% | -11.6% |
| Paper recipe (5-min, resting entry) · range middle stop · +3% target | 3500 | 34% | +0.074 | -0.051 | -0.127 | -1.81 | 61% | 15% | 23% | -9.9% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · lock 33% after 2R | 3871 | 37% | +0.025 | -0.103 | -0.180 | -4.11 | 73% | 0% | 27% | -24.6% |
| 5-min range · range middle stop · hold to close | 8949 | 30% | +0.063 | -0.089 | -0.180 | -4.46 | 65% | 0% | 35% | -14.8% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · breakeven at 1R | 3871 | 23% | +0.045 | -0.083 | -0.160 | -3.02 | 75% | 0% | 25% | -17.0% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 2R | 3871 | 37% | +0.018 | -0.110 | -0.187 | -4.59 | 78% | 0% | 22% | -21.9% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · +3% target | 2274 | 20% | +0.151 | -0.056 | -0.180 | -1.05 | 80% | 13% | 7% | -13.8% |
| Paper recipe (5-min, resting entry) · range middle stop · 1R trailing stop | 3500 | 46% | +0.060 | -0.072 | -0.151 | -3.49 | 91% | 0% | 9% | -11.5% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · +3% target | 3871 | 34% | +0.034 | -0.088 | -0.161 | -3.47 | 62% | 14% | 25% | -24.1% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · 1R trailing stop | 3871 | 45% | +0.029 | -0.099 | -0.176 | -5.02 | 92% | 0% | 8% | -18.0% |
| 15-min range · range middle stop · 2R target | 9071 | 38% | +0.016 | -0.098 | -0.165 | -7.36 | 52% | 22% | 27% | -21.2% |
| Paper recipe (5-min, resting entry) · range middle stop · lock 50% after 1R | 3500 | 51% | +0.054 | -0.077 | -0.157 | -3.74 | 91% | 0% | 9% | -12.8% |
| 5-min range · 10% ATR stop · hold to close | 5861 | 19% | +0.150 | -0.069 | -0.200 | -1.84 | 80% | 0% | 20% | -17.2% |
| 5-min range · range middle stop · 2R target | 8949 | 37% | +0.059 | -0.070 | -0.147 | -4.71 | 59% | 30% | 11% | -19.7% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 3R | 2274 | 28% | +0.105 | -0.114 | -0.245 | -2.48 | 96% | 0% | 4% | -18.4% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 2R | 2274 | 36% | +0.130 | -0.089 | -0.220 | -2.12 | 97% | 0% | 3% | -16.3% |
| 5-min range · 25% ATR stop · hold to close | 9854 | 35% | +0.041 | -0.085 | -0.161 | -5.34 | 58% | 0% | 42% | -20.8% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · +2% target | 2274 | 23% | +0.113 | -0.085 | -0.204 | -1.87 | 76% | 21% | 3% | -15.5% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · lock 67% after 3R | 2274 | 28% | +0.112 | -0.107 | -0.239 | -2.63 | 98% | 0% | 2% | -16.8% |
| 15-min range · range middle stop · hold to close | 9071 | 35% | +0.010 | -0.118 | -0.195 | -7.51 | 54% | 0% | 46% | -29.4% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · lock 50% after 1R | 3871 | 50% | +0.022 | -0.106 | -0.183 | -5.46 | 92% | 0% | 8% | -25.4% |
| 15-min range · 25% ATR stop · 2R target | 9464 | 38% | +0.012 | -0.101 | -0.169 | -7.83 | 52% | 21% | 27% | -30.5% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · 2R target | 2274 | 36% | +0.085 | -0.094 | -0.202 | -3.01 | 64% | 36% | 0% | -13.3% |
| 15-min range · 25% ATR stop · hold to close | 9464 | 36% | +0.025 | -0.103 | -0.179 | -6.74 | 53% | 0% | 47% | -29.4% |
| Paper recipe (5-min, resting entry) · range middle stop · +1% target | 3500 | 48% | +0.024 | -0.083 | -0.147 | -4.21 | 50% | 46% | 5% | -20.0% |
| 15-min range · 10% ATR stop · hold to close | 5638 | 19% | +0.026 | -0.195 | -0.327 | -5.74 | 79% | 0% | 21% | -36.0% |
| 5-min range · 25% ATR stop · 2R target | 9854 | 38% | +0.022 | -0.088 | -0.154 | -6.64 | 56% | 25% | 19% | -28.5% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · lock 50% after 1R | 2274 | 48% | +0.100 | -0.120 | -0.251 | -3.60 | 99% | 0% | 1% | -20.2% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · +1% target | 3871 | 47% | -0.002 | -0.106 | -0.168 | -5.88 | 50% | 44% | 6% | -27.4% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · +1% target | 2274 | 36% | +0.083 | -0.100 | -0.210 | -3.07 | 64% | 35% | 0% | -16.1% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · 1R trailing stop | 2274 | 42% | +0.087 | -0.132 | -0.263 | -4.64 | 100% | 0% | 0% | -20.8% |
| Paper recipe (5-min, resting entry) · range middle stop · +0.5% target | 3500 | 63% | +0.014 | -0.081 | -0.137 | -5.64 | 36% | 63% | 1% | -27.8% |
| Paper recipe (5-min, resting entry) · 25% ATR stop · +0.5% target | 3871 | 62% | -0.005 | -0.097 | -0.152 | -7.28 | 37% | 62% | 1% | -30.5% |
| 5-min range · 10% ATR stop · 2R target | 5861 | 36% | +0.083 | -0.097 | -0.205 | -4.97 | 64% | 36% | 0% | -31.4% |
| 15-min range · 10% ATR stop · 2R target | 5638 | 34% | +0.026 | -0.157 | -0.267 | -8.04 | 65% | 34% | 1% | -37.2% |
| Paper recipe (5-min, resting entry) · 10% ATR stop · +0.5% target | 2274 | 50% | +0.037 | -0.129 | -0.228 | -5.54 | 50% | 50% | 0% | -21.7% |

![Equity](equity.png)

Limits: core list only (no historical top-mover lists), 1-minute bars, no dynamic correlation guard or daily loss limit. "Half off at 2R" trades that hit the target count in neither the stop nor the target column. Files: `results.csv`, `trades.csv.gz`.
