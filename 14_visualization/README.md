# 14. Visualization with pandas and matplotlib

`df.plot(kind=...)` or `df.plot.<kind>()` draws with matplotlib and returns an `Axes`, so titles, labels,
limits and annotations are set with normal matplotlib calls. Seaborn uses the same figures and adds
statistical plots.

| Question | Plot |
|---|---|
| change over time | `line` |
| compare categories | `bar`, `barh` (sorted) |
| parts of a whole | stacked `bar` |
| distribution | `hist`, `kde`, `box` |
| relation of two numbers | `scatter`, `scatter_matrix` |
| a matrix of values | `imshow` or `seaborn.heatmap` of a pivot table |

Practical rules: sort bars, label axes with units, start bar axes at zero, keep colours meaningful,
and save with `fig.savefig(path, dpi=150, bbox_inches="tight")`.

## Notebook

[14_visualization.ipynb](14_visualization.ipynb)

1. Line plots of a smoothed series
2. Horizontal and stacked bar charts (drinks by continent)
3. Histogram, KDE and grouped box plot (Titanic)
4. Coloured scatter plot and scatter matrix (advertising)
5. Subplots with shared axes
6. Annotated heatmap of a pivot table; correlation heatmap
7. Saving figures
