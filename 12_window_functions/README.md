# 12. Window functions

A window function returns one value per row, computed from that row and its neighbours.

| Method | Window | Typical use |
|---|---|---|
| `rolling(n)` / `rolling("7D")` | last n rows / last 7 days | moving averages, volatility |
| `expanding()` | all rows so far | running max, cumulative mean |
| `ewm(span=n)` | all rows, exponentially decaying weights | smoothing that reacts faster |
| `shift(k)` | row k steps back | lags, period-over-period comparisons |
| `diff`, `pct_change` | change vs k steps back | growth rates |

Points to remember:

- The first `n - 1` rolling values are `NaN` unless `min_periods` is lowered.
- `center=True` centres the window (useful for smoothing, not for forecasting, as it uses future values).
- Time-based windows (`"7D"`) need a sorted DatetimeIndex and handle gaps correctly.
- `groupby(key).rolling(...)` restarts the window for each group.
- `rolling().apply(func, raw=True)` passes NumPy arrays and is much faster than Series.

## Notebook

[12_window_functions.ipynb](12_window_functions.ipynb)

1. Rolling mean and standard deviation, plotted
2. `min_periods` and `center`
3. Row-count vs time-based windows on irregular data
4. Expanding max, mean and drawdown
5. EWM vs simple moving average
6. `shift`, `diff`, `pct_change`
7. Rolling, cumulative and lagged values per group
8. Custom window functions and rolling rank
9. Real data: returns, volatility, drawdown and rolling correlation for five stocks
