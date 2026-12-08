# 18. Tips and tricks

Modern pandas idioms, each demonstrated on the retail data and checked against the pandas 3.1
documentation. Version notes mark recent features.

| Area | Tips |
|---|---|
| Method chaining | parenthesised chains; `assign`, `loc[lambda d: ...]`, `pd.col()` (3.0); `pipe` for your own functions; dynamic names with `assign(**{...})` |
| Selecting | `query` with `@var` and backticks; `DataFrame.select` (3.1); `filter(cond=...)` (3.1); `select_dtypes`, `filter(regex=)`; `isin`, `between` |
| Copy-on-Write | one-step `.loc` assignment; reassign instead of `inplace`; no defensive `.copy()` |
| GroupBy | named aggregation; top-n per group with sort + `head`; `idxmax` per group; `cumcount`, `ngroup`; `transform` shares; dict aggregation |
| Conditional columns | `Series.case_when` (2.2); `map` with a dict; `pd.cut` |
| Cleaning | normalise column names in one chain; `rename(columns=func)`; `str.split` + `explode`; `combine_first`; `dropna(how="all")` |
| Dtypes and Arrow | `convert_dtypes(dtype_backend="pyarrow")`; `.list` and `.struct` accessors (2.2); `read_csv(engine="pyarrow")`; callable `usecols` |
| Inspecting | `info(memory_usage="deep")`; `compare`; `pd.testing.assert_frame_equal`; multi-column `value_counts`; one-line profile |
| Dates | `dt.day_name`; `pd.Grouper`; business days; partial-string slicing |
| Small things | `sample(frac=1)`; `nlargest`; `squeeze`; totals row; `option_context`; `describe_option` |

## Notebook

[18_tips_and_tricks.ipynb](18_tips_and_tricks.ipynb)

See also [17_pandas_2_and_3](../17_pandas_2_and_3) for the behaviour changes behind several of these
tips, and [cheatsheet.md](../cheatsheet.md) for a one-page reference.
