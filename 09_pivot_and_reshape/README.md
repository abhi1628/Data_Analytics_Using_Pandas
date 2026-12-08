# 09. Pivot and reshape

**Long** data has one row per observation (`region, month, units`). **Wide** data spreads one variable
across columns (one column per month). Groupby, merge and most plotting libraries work best with long
data; reports and spreadsheets usually want wide.

| From | To | Function |
|---|---|---|
| long | wide, unique pairs | `pivot` |
| long | wide, with aggregation | `pivot_table` (`aggfunc`, `margins`) |
| wide | long | `melt`, `wide_to_long` |
| index level | columns | `unstack` |
| columns | index level | `stack` |
| two factors | frequency table | `crosstab` (`normalize`, `margins`) |
| list cells | one row per item | `explode` |
| category | indicator columns | `get_dummies` |

`pivot` raises when an (index, column) pair occurs more than once; use `pivot_table` in that case.

## Notebook

[09_pivot_and_reshape.ipynb](09_pivot_and_reshape.ipynb)

1. `pivot`
2. `pivot_table` with totals and several values
3. `melt`
4. `stack` and `unstack`
5. `crosstab` on Titanic survival
6. `wide_to_long`, `explode`, `get_dummies`
7. Real data: airline passengers by year and month
