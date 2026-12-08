# 17. pandas 2.x and 3.x changes

pandas 3.0 (January 2026) and 3.1 (October 2026) change some defaults that can silently alter results
in older code. Main points:

| Change | Version | What to do |
|---|---|---|
| Copy-on-Write is the only mode; chained assignment never works | 3.0 | set values with one `.loc[...] =` call; reassign instead of `inplace` on a column |
| Text columns infer the `str` dtype (Arrow-backed when available) | 3.0 | test with `pd.api.types.is_string_dtype`, not `== object` |
| Datetime resolution inferred (usually `us`), integers with `unit=` too in 3.1 | 3.0, 3.1 | call `.dt.as_unit("ns")` before converting to integers |
| `pd.col()` expressions; `DataFrame.select` | 3.0, 3.1 | optional replacement for small lambdas |
| `inplace=True` deprecated for `drop`, `rename`, `set_index`, `sort_values` and others | 3.1 | `df = df.drop(...)` |
| `groupby` on categoricals defaults to `observed=True` | 3.0 | pass `observed=False` to keep empty categories |
| `ME`, `QE`, `YE`, `h`, `min`, `s` frequency aliases | 2.2 | replace `M`, `Q`, `Y`, `H`, `T`, `S` |
| `DataFrame.map` replaces `applymap` | 2.1 | rename calls |
| Arrow-backed dtypes, `dtype_backend="pyarrow"` | 2.0 | optional; faster strings and Parquet I/O |
| Python 3.11+, `pytz` optional (`zoneinfo` default) | 3.0 | |

Sources: [3.0 release notes](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html),
[3.1 release notes](https://pandas.pydata.org/docs/whatsnew/v3.1.0.html),
[migration guide](https://pandas.pydata.org/docs/user_guide/migration.html).

## Notebook

[17_pandas_2_and_3.ipynb](17_pandas_2_and_3.ipynb) demonstrates each change on pandas 3.1.

1. Copy-on-Write and chained assignment
2. The `str` dtype
3. Datetime resolution
4. `pd.col()` and `DataFrame.select`
5. `inplace` deprecations
6. Arrow-backed dtypes
7. Other changes since 2.0
