# 16. Performance: vectorization and memory

Speed, roughly fastest first:

1. vectorized column operations (`df.a * df.b`, comparisons, `.str`, `.dt`)
2. built-ins for conditional logic: `np.where`, `np.select`, `Series.case_when`, `pd.cut`, `map` with a dict
3. `groupby` with built-in aggregations
4. `apply` (row-wise `axis=1` is the slowest form)
5. `itertuples`, then `iterrows`

Memory:

- `category` for repeated text values
- smallest numeric type that fits (`downcast="integer"`, `float32`)
- read only needed columns, set dtypes at read time
- Parquet for intermediate data

Copy-on-Write (always on since 3.0) means column selections and many methods share data until one side
is modified, so defensive `.copy()` calls are unnecessary.

Measure before optimising: `%timeit` in Jupyter, `df.memory_usage(deep=True)`, `df.info(memory_usage="deep")`.

## Notebook

[16_performance.ipynb](16_performance.ipynb). All timings are measured when the notebook runs.

1. `iterrows`, `itertuples`, `apply` and vectorized code compared
2. Conditional labels: loop vs `np.select` vs `pd.cut`; `case_when`
3. Memory savings from dtypes and categoricals; faster groupby
4. Reading fewer columns; CSV vs Parquet
5. `eval` and `query`
6. Copy-on-Write and shared memory
7. Checklist
