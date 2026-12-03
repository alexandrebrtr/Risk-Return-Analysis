import numpy as np
import pandas as pd
import pytest

from core.returns import (
    annualized_return, compute_returns, cumulative_return,
    log_returns, simple_returns, wealth_index,
)


@pytest.fixture
def prices():
    idx = pd.date_range("2024-01-01", periods=3, freq="B")
    return pd.Series([100.0, 110.0, 99.0], index=idx, name="TEST")


# ── Rendements ──────────────────────────────────────────────────
def test_simple_returns_values(prices):
    r = simple_returns(prices)
    assert len(r) == 2
    assert r.iloc[0] == pytest.approx(0.10)
    assert r.iloc[1] == pytest.approx(-0.10)


def test_log_returns_values(prices):
    r = log_returns(prices)
    assert r.iloc[0] == pytest.approx(np.log(1.10))


def test_log_and_simple_are_consistent(prices):
    np.testing.assert_allclose(np.log1p(simple_returns(prices)), log_returns(prices))


def test_dataframe_works_per_column():
    idx = pd.date_range("2024-01-01", periods=3, freq="B")
    df = pd.DataFrame({"A": [100, 110, 121], "B": [50, 50, 50]}, index=idx, dtype=float)
    r = simple_returns(df)
    assert r.shape == (2, 2)
    np.testing.assert_allclose(r["A"], [0.10, 0.10])
    np.testing.assert_allclose(r["B"], [0.0, 0.0])


# ── Agrégation ──────────────────────────────────────────────────
def test_wealth_index(prices):
    w = wealth_index(simple_returns(prices), base=100)
    np.testing.assert_allclose(w.values, [110.0, 99.0])


def test_wealth_index_same_from_log(prices):
    w_simple = wealth_index(simple_returns(prices))
    w_log = wealth_index(log_returns(prices), kind="log")
    np.testing.assert_allclose(w_simple.values, w_log.values)


def test_cumulative_return(prices):
    # +10 % puis -10 % = -1 % (et non 0 %)
    assert cumulative_return(simple_returns(prices)) == pytest.approx(-0.01)


def test_annualized_return_one_year():
    r = pd.Series([0.001] * 252)
    assert annualized_return(r, periods=252) == pytest.approx(1.001**252 - 1)


def test_annualized_return_two_years():
    # +21 % sur 2 ans (504 jours) = +10 % par an
    r = pd.Series([0.0] * 503 + [0.21])
    assert annualized_return(r, periods=252) == pytest.approx(0.10)


# ── Erreurs attendues ───────────────────────────────────────────
def test_invalid_kind_raises(prices):
    with pytest.raises(ValueError):
        compute_returns(prices, kind="bidon")


def test_too_few_prices_raises():
    with pytest.raises(ValueError):
        simple_returns(pd.Series([100.0]))


def test_negative_price_raises():
    with pytest.raises(ValueError):
        simple_returns(pd.Series([100.0, -5.0]))
