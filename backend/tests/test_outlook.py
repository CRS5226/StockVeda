import numpy as np
import pandas as pd

from backend.core import outlook


def test_pattern_stats_average_the_five_day_move(monkeypatch):
    closes = np.arange(100.0, 140.0)  # rises by 1 every day
    df = pd.DataFrame({
        "date": pd.date_range("2026-01-01", periods=len(closes)).strftime("%Y-%m-%d"),
        "open": closes, "high": closes + 1, "low": closes - 1, "close": closes,
        "volume": 1000.0,
    })
    signals = np.zeros(len(closes), dtype=int)
    signals[:3] = 100  # the pattern was seen on the first three days
    hit = {"pattern": "CDLHAMMER", "date": df["date"].iloc[-1], "label": "H", "bias": "bullish"}
    monkeypatch.setattr(outlook, "detect_patterns", lambda _: [hit])
    monkeypatch.setattr(outlook.talib, "CDLHAMMER", lambda *_: signals)

    stats = outlook.compute_outlook(df)["pattern_stats"][0]

    # Moves of 5 points from 100, 101 and 102
    assert stats["occurrences"] == 3
    assert stats["avg_move5d"] == 4.95
    assert stats["avg_win5d"] == 4.95
