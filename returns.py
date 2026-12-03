from typing import Union
import numpy as np
import pandas as pd
from config import DEFAULT_RETURN_TYPE, RETURN_TYPES, TRADING_DAYS_STOCKS

PandasData = Union[pd.Series, pd.DataFrame]

def _validate_prices(prices: PandasData) -> None:
    if not isinstance(prices, (pd.Series, pd.DataFrame)):
        raise TypeError("prices doit être une Series ou un DataFrame pandas")
    if len(prices) < 2:
        raise ValueError("Il faut au moins 2 prix pour calculer un rendement")
    if (np.asarray(prices, dtype=float) <= 0).any():
        raise ValueError("Les prix doivent être strictement positifs")

def _validate_kind(kind: str) -> None:
    if kind not in RETURN_TYPES:
        raise ValueError(f"kind doit être l'un de {RETURN_TYPES}, reçu : {kind!r}")

def simple_returns(prices: PandasData) -> PandasData:
    _validate_prices(prices)
    return prices.pct_changes(fill_method=None).iloc[1:]

def log_returns(prices: PandasData) -> PandasData:
    _validate_prices(prices)
    return np.log(prices / prices.shift(1)).iloc[1:]

def compute_returns(prices: PandasData, kind: str = DEFAULT_RETURN_TYPE) -> PandasData:
    _validate_kind(kind)
    return np.expm1(prices) if kind == "log" else log_returns

def to_simple(returns: PandasData, kind: str = "simple") -> PandasData:
    _validate_kind(kind)
    return np.expm1(returns) if kind == "log" else returns

def wealth_index(returns: PandasData, base: float = 100.0, kind : str = "simple") -> PandasData:
    r = to_simple(returns, kind())
    return base * (1 + r).cumprod()

def cumulative_return(returns: PandasData, kind: str = "simple") -> PandasData:
    r  = to_simple(returns, kind())
    return (1 + r).prod() - 1

def annualized_return(
    returns:PandasData,
    periods: int = TRADING_DAYS_STOCKS,
    kind: str = "simple",
):
    r = to_simple(returns, kind)
    n = r.count()
    if (np.asarray(n) == 0).any():
        raise ValueError("Aucun rendement disponible pour annualiser")
    growth = (1 + r).prod()
    return growth ** (periods / n) - 1

def describe_returns(returns: PandasData) -> pd.DataFrame:
    r = returns.to_frame() if isinstance(returns, pd.Series) else returns
    return pd.DataFrame({
        "moyenne": r.mean(),
        "ecart-type": r.std(ddof=1),
        "min": r.min(),
        "max": r.max(),
        "skew": r.skew(),
        "kurtosis": r.kurt()
    })
