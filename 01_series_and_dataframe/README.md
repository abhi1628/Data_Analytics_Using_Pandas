# 01. Series and DataFrame

A `Series` is a one-dimensional array of values with an index of labels. A `DataFrame` is a set of
Series that share one index; each column has its own dtype. Almost everything in pandas comes back to
two ideas:

- **Labels, not positions.** Arithmetic between objects aligns on index labels; labels found on only
  one side produce missing values.
- **Whole-column operations.** Methods and operators act on every element at once, which is both
  shorter and much faster than looping.

Most methods return a new object. Reassign the result (`df = df.drop(columns="x")`); `inplace=True`
is deprecated for most methods in pandas 3.1.

## Notebooks

| Notebook | Contents |
|---|---|
| [01_series_and_dataframe_basics.ipynb](01_series_and_dataframe_basics.ipynb) | creating Series and DataFrames, index alignment, `info`/`describe`, adding/renaming/dropping columns, `assign` and `pd.col`, sorting, reductions |
| [drinks_by_country.ipynb](drinks_by_country.ipynb) | original Day 01 notebook: inspecting the drinks-by-country data, selecting, adding, renaming and dropping columns |

## Key methods

`pd.Series`, `pd.DataFrame`, `head`, `tail`, `info`, `describe`, `shape`, `dtypes`, `assign`, `rename`,
`drop`, `sort_values`, `sort_index`, `nlargest`, `value_counts`, `agg`
