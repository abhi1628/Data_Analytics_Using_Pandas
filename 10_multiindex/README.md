# 10. MultiIndex

A `MultiIndex` gives rows or columns several levels, such as (year, city, category). It appears after
`groupby` on several keys, `pivot_table` with several column keys, or `set_index` with a list.

| Task | Tool |
|---|---|
| select an outer level | `s.loc[2024]` |
| select a full combination | `s.loc[(2024, "Pune", "Books")]` |
| slice inner levels | `s.loc[pd.IndexSlice[:, ["Delhi", "Mumbai"], "Books"]]` |
| take one value on any level | `s.xs("Books", level="category")` |
| aggregate by level | `s.groupby(level="year").sum()` |
| reorder levels | `swaplevel`, `reorder_levels`, then `sort_index` |
| move a level between rows and columns | `unstack`, `stack` |
| flatten column levels | `df.columns = [f"{a}_{b}" for a, b in df.columns]` |
| go back to plain columns | `reset_index()` |

Sort the index (`sort_index()`) before slicing; unsorted MultiIndexes are slower and some slices raise.

## Notebook

[10_multiindex.ipynb](10_multiindex.ipynb), using the retail sales table.

1. Creating a MultiIndex from `groupby`, `from_product`, `from_tuples`
2. Selecting with tuples and `pd.IndexSlice`
3. Cross-sections with `xs`
4. Aggregating by level; year-on-year growth by category
5. `swaplevel`, `reorder_levels`, `rename_axis`
6. MultiIndex columns from `pivot_table`; selecting, flattening and stacking them
7. When to `reset_index`
