from datetime import date, timedelta
from typing import Final

TRADING_DAYS_STOCKS: Final[int] = 252
TRADING_DAYS_CRYPTO: Final[int] = 365

DEFAULT_RISK_FREE_RATE: Final[float] = 0.0

DEFAULT_TICKERS: Final[list[str]] = ["MC.PA", "AIR.PA", "^FCHI"]
DEFAULT_LOOKBACK_YEARS: Final[int] = 5
DEFAULT_END_DATE: Final[date] = date.today()
DEFAULT_START_DATE: Final[date] = DEFAULT_END_DATE - timedelta(days=365 * DEFAULT_LOOKBACK_YEARS)

RETURN_TYPES: Final[tuple[str, ...]] = ("simple", "log")
DEFAULT_RETURN_TYPE: Final[str] = "simple"

ROLLING_WINDOWS: Final[dict[str, int]] = {
    "1 mois": 21,
    "3 mois": 63,
    "6 mois": 126,
    "1 an": 252,
}
DEFAULT_ROLLING_WINDOW: Final[int] = 21

MAX_FFILL_DAYS: Final[int] = 3
MIN_OBSERVATIONS: Final[int] = 60
MAX_DAILY_JUMP: Final[float] = 0.5
MAX_MISSING_RATIO: Final[float] = 0.10

KEY_PRICES: Final[str] = "prices"
KEY_WEIGHTS: Final[str] = "weights"
KEY_RF: Final[str] = "risk_free_rate"
KEY_PERIODS: Final[str] = "periods_per_year"
KEY_RETURN_TYPE: Final[str] = "return_type"

APP_TITLE: Final[str] = "Analyse Rendement / Risque"
PCT_FORMAT: Final[str] = "{:.2%}"
RATIO_FORMAT: Final[str] = "{:.2f}"
