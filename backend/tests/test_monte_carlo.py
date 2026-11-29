"""Tests for Monte Carlo / GBM helpers — synthetic data, no network."""

import numpy as np
import pandas as pd

from backend.core.monte_carlo import estimate_drift_volatility, simulate_gbm_paths


def test_flat_prices_have_no_drift_and_no_volatility():
    assert estimate_drift_volatility(pd.Series([100.0, 100.0, 100.0])) == (0.0, 0.0)


def test_paths_start_at_the_last_price_and_have_the_right_shape():
    paths = simulate_gbm_paths(100.0, 0.001, 0.02, horizon_days=5, n_simulations=3, seed=1)
    assert paths.shape == (3, 6)
    assert (paths[:, 0] == 100.0).all()


def test_same_seed_gives_identical_paths():
    a = simulate_gbm_paths(100.0, 0.001, 0.02, horizon_days=5, n_simulations=3, seed=42)
    b = simulate_gbm_paths(100.0, 0.001, 0.02, horizon_days=5, n_simulations=3, seed=42)
    assert np.array_equal(a, b)


def test_doubling_prices_have_log2_drift_and_zero_volatility():
    drift, vol = estimate_drift_volatility(pd.Series([100.0, 200.0, 400.0]))
    assert abs(drift - np.log(2)) < 1e-9
    assert abs(vol - 0.0) < 1e-9