# 13. Time series

Set a `DatetimeIndex` (via `parse_dates` + `set_index`, or `pd.date_range`) and pandas gains
date-aware behaviour:

- **Partial-string selection:** `ts.loc["2024-06"]`, `ts.loc["2024-06-01":"2024-06-07"]`,
  `between_time`.
- **Resampling:** `resample("D").mean()` downsamples; `resample("6h").ffill()` upsamples. Use
  `label`/`closed` to control which edge names a bin.
- **Regular grids:** `asfreq("h")` exposes missing timestamps so they can be filled or interpolated.
- **Periods:** `to_period("M")` or fiscal quarters such as `"Q-MAR"` represent spans, not instants.
- **Seasonality:** group by `index.hour`, `index.day_of_week` or `index.month` to get profiles.
- **Lags:** `shift` builds lag features; a seasonal naive forecast ("same time last week") is the
  baseline to beat.

Frequency aliases since pandas 2.2: `h`, `min`, `s`, `D`, `W-MON`, `ME` (month end), `MS` (month start),
`QE`, `YE`, `B` (business day).

## Notebook

[13_time_series.ipynb](13_time_series.ipynb). Sections 1-7 use a synthetic hourly electricity load series; section 8 uses real weather data.

1. Building and inspecting a DatetimeIndex
2. Selecting by date and time of day
3. Daily, weekly and monthly resampling; upsampling
4. Finding and filling gaps
5. Periods and an April-March fiscal year
6. Hour-by-weekday load profile
7. Lag features and naive forecast error
8. Real data: Seattle weather, monthly resampling, climatology, rolling means, longest dry spell
