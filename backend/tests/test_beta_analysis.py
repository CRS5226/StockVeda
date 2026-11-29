"""Tests for compute_beta — synthetic data, no network."""

import numpy as np
import pandas as pd
import pytest

from backend.core.beta_analysis import compute_beta


def test_beta_of_double_the_index_is_two():
    idx = pd.Series(np.random.default_rng(3).normal(0, 0.01, 5))
    stock = idx * 2
    result = compute_beta(stock, idx)
    assert result["beta"] == 2.0
    assert result["r_squared"] == 1.0
    assert result["n_obs"] == 5


def test_beta_too_few_observations():
    idx = pd.Series(np.random.default_rng(1).normal(0, 0.01, 1))
    result = compute_beta(idx, idx)
    assert result["beta"] is None
    assert result["n_obs"] == 1


def test_beta_flat_index_returns_none():
    idx = pd.Series([0.0] * 5)
    stock = pd.Series([0.1, 0.2, 0.15, 0.18, 0.22])
    result = compute_beta(stock, idx)
    assert result["beta"] is None
    assert result["n_obs"] == 5