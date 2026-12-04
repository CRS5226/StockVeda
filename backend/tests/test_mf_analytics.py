import pandas as pd

from backend.core.mf_analytics import _xirr, max_drawdown


def test_max_drawdown_is_the_biggest_fall_from_a_peak():
    nav = pd.Series([100, 120, 90, 110, 80])
    assert max_drawdown(nav) == -33.33  # from the peak of 120 down to 80


def test_max_drawdown_of_a_rising_series_is_zero():
    assert max_drawdown(pd.Series([100, 101, 102])) == 0.0


def test_xirr_of_a_ten_percent_year():
    flows = [(pd.Timestamp("2025-01-01"), -100.0), (pd.Timestamp("2026-01-01"), 110.0)]
    assert abs(_xirr(flows) - 0.10) < 1e-3


def test_xirr_needs_at_least_two_cash_flows():
    assert _xirr([(pd.Timestamp("2025-01-01"), -100.0)]) is None

def test_max_drawdown_of_an_empty_series_is_None():
    assert max_drawdown(pd.Series([])) is None