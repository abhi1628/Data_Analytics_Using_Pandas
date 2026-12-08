# 06. String and datetime operations

**Strings.** The `.str` accessor exposes vectorized versions of Python string methods (`lower`, `strip`,
`replace`, `split`, `startswith`, `len`, slicing) plus regex tools:

- `str.contains(pattern)` for filtering
- `str.extract(r"(group)")` to pull parts out into columns; named groups become column names
- `str.replace(pattern, repl, regex=True)`
- `str.split(expand=True)` for columns, `str.split().explode()` for rows

**Datetimes.** Parse with `pd.to_datetime`; pass `format=` whenever you know it. Since pandas 3.0 parsed
strings default to microsecond resolution. `errors="coerce"` turns bad values into `NaT`. With mixed
inputs, `dayfirst=True` applies to every value, including ISO dates.

The `.dt` accessor gives calendar parts (`year`, `month`, `day_of_week`, `hour`, `day_name()`),
rounding (`floor`, `ceil`), formatting (`strftime`), periods (`to_period`) and time zones
(`tz_localize`, `tz_convert`).

Differences of timestamps are `Timedelta`s (`.dt.total_seconds()`). Calendar-aware shifts use
`DateOffset` and `pd.offsets` (`MonthEnd`, `BDay`).

## Notebook

[06_string_and_datetime_ops.ipynb](06_string_and_datetime_ops.ipynb)

1. Common `.str` methods
2. `contains`, `extract` (Titanic passenger titles), `replace`
3. `split` and `explode`
4. `to_datetime`: formats, `dayfirst`, coercion, Unix timestamps
5. The `.dt` accessor
6. Time zones
7. Timedeltas and offsets
