# 05. Dtypes and categoricals

| Kind | NumPy-backed | Nullable / extension | Notes |
|---|---|---|---|
| integer | `int8`..`int64` | `Int8`..`Int64` | NumPy ints cannot hold missing values; they become float |
| float | `float32`, `float64` | `Float64` | |
| boolean | `bool` | `boolean` | |
| text | | `str` (default since 3.0), `string` | `str` uses `NaN`, `string` uses `pd.NA` |
| datetime | `datetime64[unit]` | `datetime64[unit, tz]` | unit inferred since 3.0, usually `us` |
| categorical | | `category` | few distinct values, optional order |
| Arrow | | `int64[pyarrow]`, `string[pyarrow]`, ... | via `dtype_backend="pyarrow"` |

Conversions: `astype`, `pd.to_numeric(errors="coerce", downcast=...)`, `pd.to_datetime`,
`convert_dtypes`.

Use `category` for low-cardinality text: it stores each value once plus integer codes, saves memory,
speeds up `groupby`, and supports ordering (`S < M < L`). `pd.cut` and `pd.qcut` produce ordered
categoricals from numbers. Since pandas 3.0, `groupby` on a categorical uses `observed=True` by default.

Check dtypes with `pd.api.types` functions (`is_string_dtype`, `is_numeric_dtype`) instead of comparing
with `object`, which breaks under the pandas 3 `str` dtype.

## Notebook

[05_dtypes_and_categoricals.ipynb](05_dtypes_and_categoricals.ipynb)

1. Dtype overview
2. `astype`, `to_numeric`, `to_datetime`, downcasting
3. Nullable dtypes and three-valued logic with `pd.NA`
4. The pandas 3 `str` dtype
5. Categoricals: memory, ordering, `cut`, `observed`
6. `convert_dtypes` and Arrow-backed columns, memory comparison
