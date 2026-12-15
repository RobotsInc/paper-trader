"""Strategy settings. Change these to tune the bot."""
import os

# ---- Universe / scanner ----
# Strategy v3 = the "stocks in play" opening-range breakout from Zarattini, Barbon & Aziz
# ("A Profitable Day Trading Strategy for the U.S. Equity Market"), chosen by our 12-month
# backtest (data/backtest/REPORT.md). Each morning the bot scans CORE + Alpaca's most-active and
# top-mover lists and trades the MAX_UNIVERSE names with the highest relative volume.
SCAN_MOST_ACTIVES = 50
SCAN_MOVERS = 25              # top gainers + top losers each
MAX_UNIVERSE = 20             # trade the 20 names with the highest relative volume
MIN_PRICE = 10.0             # paper uses $5; our backtest only covered ~$10+ names, so stay there
MIN_AVG_VOLUME = 1_000_000    # 14-day average daily volume (all exchanges)
MIN_ATR = 0.50                # 14-day average true range, in dollars
MIN_RELVOL = 1.0              # first-5-min volume vs the same 5 minutes averaged over the last 14 days
# Leveraged / inverse ETFs: they just duplicate index bets at 2-3x, so the scanner skips them.
EXCLUDE = {
    "TQQQ", "SQQQ", "SPXL", "SPXS", "SPXU", "UPRO", "SSO", "SDS", "QLD", "QID", "TNA", "TZA", "UDOW", "SDOW",
    "SOXL", "SOXS", "TECL", "TECS", "FAS", "FAZ", "LABU", "LABD", "NUGT", "DUST", "JNUG", "JDST", "BOIL", "KOLD",
    "UCO", "SCO", "UVXY", "SVXY", "VXX", "VIXY", "TSLL", "TSLZ", "TSLQ", "NVDL", "NVDU", "NVDD", "NVDQ", "NVDX",
    "MSTU", "MSTX", "MSTZ", "CONL", "AMDL", "AAPU", "GGLL", "METU", "AMZU", "BITX", "ETHU", "SH", "PSQ", "DOG",
    "YINN", "YANG", "FNGU", "FNGD", "BULZ", "BERZ", "SMST", "PLTU", "HOOX",
}

MARKET_OPEN = "09:30"        # ET
OPENING_RANGE_MIN = 5        # opening range = first 5 minutes (9:30-9:35)
MIN_RANGE_BARS = 3
ENTRY_CUTOFF = "14:30"       # no new trades after this (ET)
FLATTEN_AT = "15:45"         # close everything after this (ET) - never hold overnight
CHECK_EVERY = 30             # seconds between checks within a run
LOOP_SECONDS = 250           # each run keeps checking this long (~5 min per run incl. setup)

# ---- Entries ----
DIRECTION = "candle"         # "candle": trade only the way the first 5-min candle closed (green -> long
                             # above the range, red -> short below it). "both": either breakout.
ALLOW_SHORTS = False         # longs only since 2026-12-14: over 4 years of backtest, shorts lost money
                             # every year (Dec 2022 - Dec 2026, -0.15R/trade), longs were mostly positive
MIN_RANGE_ATR = 0.5          # only trade if the first 5 minutes' range is >= 50% of the stock's 14-day ATR
                             # (a stock that is really moving today). Longs + this filter: +0.22R/trade on
                             # Dec 2022 - Dec 2025, +0.26R on the next year; not yet statistically proven.
MARKET_FILTER = False        # True = longs only when SPY > its VWAP, shorts only when SPY < its VWAP.
VWAP_FILTER = False          # True = longs only above the stock's VWAP, shorts only below
MAX_CHASE = None             # skip if price is more than this many range-widths past the breakout (None = off)
# Resting entries (since 2026-12-11): instead of spotting a breakout up to 30s late and sending a market
# order (live fills averaged ~0.15R worse than the trigger), the bot parks a stop-limit order at the range
# edge once price gets close, so the fill happens at the edge - the trade the backtest tested.
ENTRY_MODE = "resting"       # "resting" = stop-limit orders at the range edge; "market" = old behaviour
ARM_WITHIN_R = 1.0           # park the order when price is within 1 stop-width of the range edge
DISARM_BEYOND_R = 2.0        # pull it (freeing the slot) if price drifts back > 2 stop-widths away
ENTRY_LIMIT_R = 0.25         # stop-limit: pay at most 0.25 stop-widths past the edge, else no fill
MAX_CHASE_ATR = 0.2          # skip if price is already > 0.2 x ATR past the range edge (2 stop-widths): the
                             # backtest entered at the edge, so a late, stretched entry isn't the tested trade

# ---- Exits ----
STOP_ATR = 0.10              # stop = 10% of the stock's 14-day ATR from entry (None = middle of the range)
TARGET_R = None              # profit target as a multiple of risk; None = no target, hold until FLATTEN_AT
MIN_STOP_PCT = 0.003         # skip calm names whose stop would be < 0.30% away: trading costs eat
                             # tight stops (backtest: stops under ~0.30% lost money after costs in both
                             # the train and test stretches; was 0.25% until 2026-12-11)
EST_SLIPPAGE_BPS = 3         # paper fills are perfect; the scorecard also shows P&L after this much
                             # slippage per side (0.03%) to estimate real-money results

# ---- Risk ----
RISK_PER_TRADE = 0.005       # risk 0.5% of equity per trade (entry -> stop)
MAX_POSITION_PCT = 1.00      # a single position can be up to 100% of equity (was 20% until 2026-12-14,
                             # which capped most trades well below the 0.5% risk target)
MAX_OPEN_POSITIONS = 5
MAX_PER_SIDE = 3             # at most 3 longs and 3 shorts, so one direction can't fill every slot
# Don't stack the same bet: skip a new trade if it moves almost in lockstep with a position already
# held on the same side (5-min returns today, correlation >= MAX_CORRELATION), or shares a GROUP with one.
MAX_CORRELATION = 0.75
GROUPS = {
    "us_index": {"SPY", "QQQ", "IWM", "DIA", "XLK", "ARKK", "RSP", "VOO", "IVV", "VTI", "QQQM", "MDY"},
    "semis": {"SMH", "SOXX", "NVDA", "AMD", "AVGO", "MU", "TSM", "ARM", "SMCI", "MRVL", "QCOM", "TXN",
              "AMAT", "LRCX", "KLAC", "INTC", "ON"},
    "crypto": {"COIN", "MSTR", "HOOD", "IBIT", "FBTC", "BITO", "GBTC", "ETHA", "MARA", "RIOT", "CLSK"},
    "big_banks": {"XLF", "JPM", "BAC", "WFC", "C", "GS", "MS"},
    "energy": {"XLE", "XOM", "CVX", "OXY", "COP", "SLB", "USO"},
    "biotech": {"XBI", "IBB", "MRNA"},
    "metals": {"GLD", "SLV", "GDX", "IAU"},
}
MAX_GROSS_EXPOSURE = 2.0     # all positions + parked entries combined capped at 200% of equity (was 150%)
DAILY_LOSS_LIMIT = 0.025     # down 2.5% on the day -> no NEW trades today; open trades keep running with
                             # their own stops, so a day that turns around can still recover (since 2026-12-14;
                             # before that it closed everything)
DAILY_HARD_STOP = 0.05       # emergency only: down 5% on the day -> close everything (e.g. a stop gapped)

# ---- Small-cap experiment: $5-10 "stocks in play" are TRACKED, NOT TRADED ----
# Paper fills on cheap stocks are unrealistic, so instead the bot logs every signal these names give,
# the real bid-ask spread at that moment (all-exchange quotes, fetched after the close), and how the
# trade would have ended. data/smallcap.csv + the scorecard show whether the edge survives the spread.
SMALLCAP_TRACK = True
SMALLCAP_MIN_PRICE = 5.0
SMALLCAP_MAX = 15

# ---- AI desk (Google Gemini free tier). Off unless AI_FILTER=on. ----
AI_FILTER = os.getenv("AI_FILTER", "off").lower() == "on"  # off by default since 2026-12-01 (no evidence it helps)
AI_MODEL = os.getenv("AI_MODEL", "auto")  # "auto" tries free Flash models in order
NEWS_LOOKBACK_HOURS = 20
