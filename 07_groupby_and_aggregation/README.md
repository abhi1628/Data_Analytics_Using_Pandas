# 07. GroupBy and aggregation

`groupby` splits rows into groups by one or more keys, applies a function to each group and combines
the results. What comes back depends on the kind of function:

| Kind | Method | Output shape |
|---|---|---|
| aggregation | `agg`, `sum`, `mean`, `size`, ... | one row per group |
| transformation | `transform`, `rank`, `cumsum`, `shift` | same rows as the input |
| filtration | `filter` | a subset of the input rows |
| anything | `apply` | depends; slowest option |

Named aggregation (`agg(new_name=("column", "func"))`) gives readable output columns. `as_index=False`
returns keys as columns. `dropna=False` keeps a group for missing keys. Keys can be columns, Series
computed on the fly, `pd.cut` bins or `pd.Grouper(freq=...)` for dates.

Prefer built-in aggregations and `transform` to `apply`; they run in optimized code.

## Notebook

[07_groupby_and_aggregation.ipynb](07_groupby_and_aggregation.ipynb)

1. Single aggregations, `size`
2. Several functions and named aggregation
3. Several keys, `unstack`, `as_index`, `dropna`
4. `transform`: group means, deviations, within-group rank and z-scores
5. `filter`
6. `apply`, and the same result without it
7. Grouping by bins, derived Series and `pd.Grouper`
8. A business example: revenue, margin, customer share, repeat purchases, order numbering
