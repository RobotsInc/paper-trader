# Paper Trader

An automated day-trading bot on an **Alpaca paper account (fake money)**, run free by GitHub Actions.
A run starts every ~5 minutes and checks the market **every 30 seconds** while it's alive, so breakouts
are caught within about half a minute.

- **Live terminal:** https://robotsinc.github.io/paper-trader/
- **Scorecard:** [SCORECARD.md](SCORECARD.md)

## How it trades (v3: "stocks in play" opening-range breakout)
Rules follow Zarattini, Barbon & Aziz, *A Profitable Day Trading Strategy for the U.S. Equity Market*,
picked over the old rules by a 12-month backtest ([`data/backtest/REPORT.md`](data/backtest/REPORT.md)).

1. **Scanner (~9:36 ET).** Scans ~110 liquid stocks/ETFs plus Alpaca's most-active and top-mover lists.
   Keeps names >= $5 with 14-day average volume >= 1M shares and a 14-day ATR >= $0.50, then ranks by
   **relative volume**: the first 5 minutes' volume vs. the same 5 minutes averaged over the last 14 days.
   The top **20** with relative volume >= 1 are today's "stocks in play".
2. **AI desk (off since 2026-12-01).** Google Gemini (free tier) reads the last ~20h of headlines for those names and writes a
   market briefing plus, for each name, a catalyst and a bias: `both`, `long` only, `short` only, or
   `block` (event risk: earnings today, CEO crisis, M&A, regulatory...).
3. **Entries.** The first 5 minutes set each stock's range. Since 2026-12-14 the bot is **longs only**
   and only trades **wide opening ranges**: the first candle must close green, the 9:30-9:35 range must be
   at least **half the stock's normal daily move (14-day ATR)**, and it buys when price breaks **above**
   the range. (Shorts lost money in every year of a 4-year backtest; narrow ranges were mostly noise.
   Longs + wide range: +0.22R/trade on Dec 2022 - Dec 2025 and +0.26R on the following year, but not
   yet statistically proven - fewer trades, about 1-2 a day.) Shorts can be switched back on with
   `ALLOW_SHORTS` in `bot/config.py`.
   Since 2026-12-11 the bot **parks a stop-limit order at the range edge** once price is within one
   stop-width of it, so the fill happens at the edge (the trade the backtest tested) instead of up to 30s
   late at market. Parked orders count toward every position limit and are pulled if price drifts away,
   at 2:30 PM, or if price jumps past the limit price. Once filled, the bot adds the protective stop on
   its next check (~30s). A breakout that happens with no order parked still enters at market as before.
4. **Exits.** Stop at **10% of the stock's 14-day ATR** from entry, held by Alpaca. Trades whose stop
   would be closer than **0.30%** of price are skipped (costs eat them). **No profit target** -
   winners ride until ~3:45 PM, when everything is closed. No new trades after 2:30 PM. Never holds overnight.

## Decision rule (written 2026-12-11, before the results are in)
Live results Nov 12 - Dec 9: 139 trades, -0.42R per trade; about 0.28R of every losing trade was fill
slippage. The resting entries and the 0.30% stop floor went live to fix that. **After 40 trading days
on these rules, if the average trade is still below zero after realistic costs (5 bps/side), the
strategy is retired rather than re-tuned.** Since longs-only + wide-range (2026-12-14) trades only
~1-2 times a day, judge it after **~100 trades** (about 3-4 months) instead: keep it if the average trade
is above zero after costs, retire it if not. Don't re-tune in between.

## Small-cap experiment ($5-$10, tracked - not traded)
The scanner also picks up to 15 in-play stocks priced $5-$10 and logs every breakout they give - but never
trades them, because paper fills on cheap stocks are unrealistic. After the close the bot pulls the real
all-exchange bid-ask spread at each signal and scores how the trade would have ended, before and after
paying that spread (`data/smallcap.csv`, summary in the scorecard). It also logs the real spread on the main
list's signals (`data/spreads.csv`) to check the backtest's 0.03%-per-side cost assumption.

## Risk limits
0.5% of equity risked per trade - max **5** positions, **no more than 3 on one side** -
max **100%** of equity per position (raised from 20% on 2026-12-14) - all positions capped at **200%** of equity -
down 2.5% on the day -> no new trades, open trades keep their own stops (so the day can still recover) -
down 5% -> emergency: close everything.

**No doubling up:** a new trade is skipped if it's the same bet as a position already held on the
same side - either in the same group (index ETFs, semis, crypto-linked, big banks, energy, biotech,
metals) or moving in near-lockstep with it today (5-min return correlation >= 0.75).
A long in one and a short in a related name is allowed - that's a hedge.
All settings live in [`bot/config.py`](bot/config.py).

## Measuring what works
Every signal the bot *didn't* take (blocked by AI, against the market trend, no free slot) is still
simulated in `data/shadow.csv`, so you can see whether each filter is earning its keep.

| File | What it is |
|---|---|
| `SCORECARD.md` | Bot vs. buy-and-hold SPY, win rate, drawdown, long vs. short, AI impact |
| `data/live.json` | Everything the terminal shows (updated every run) |
| `data/daily.csv` / `trades.csv` | One row per day / per completed trade |
| `data/shadow.csv` | Signals not taken and what they would have done |
| `data/ai_log.csv` | The AI desk's daily calls |
| `data/equity.csv` | Account equity every ~5 minutes |

## Secrets and settings
Repo secrets: `ALPACA_API_KEY`, `ALPACA_SECRET_KEY` (paper keys), `GEMINI_API_KEY`
(free from https://aistudio.google.com/apikey).
Optional repo variables: `AI_FILTER=off` to disable the AI desk; `AI_MODEL` to pin a Gemini model.

## Controls
**Actions -> paper-trader -> Run workflow** with a mode:
`run` (normal check) - `flatten` (close everything now) - `report` (rebuild scorecard) - `ai` (re-run AI desk).
Pause: **Actions -> paper-trader -> ... -> Disable workflow**.
Backtest: **Actions -> backtest -> Run workflow** (months of history, slippage) -> results in `data/backtest/`.

## Caveats
- GitHub's schedule can run late or skip; stops live at Alpaca, so exits aren't affected.
- **Paper fills are perfect.** The scorecard also shows P&L after an estimated 0.03% slippage per fill;
  the backtest says this strategy's edge is about the size of real-world trading costs.
- Shorts assume easy-to-borrow shares.
- Volume data is from the free IEX feed (a slice of total volume); fine for ranking, not exact.
- Judge it after 20+ trading days.
