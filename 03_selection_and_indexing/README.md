# 03. Selection and indexing

| Syntax | Selects by | Example |
|---|---|---|
| `df["col"]`, `df[["a", "b"]]` | column label | one column (Series) or several (DataFrame) |
| `df.loc[rows, cols]` | label; slices include the end | `df.loc[1:4, "Name":"Age"]` |
| `df.iloc[rows, cols]` | integer position; slices exclude the end | `df.iloc[:3, -2:]` |
| `df[mask]`, `df.loc[mask, cols]` | boolean Series | `df.loc[df.Age > 60, "Name"]` |
| `df.query("...")` | expression string | `df.query("Fare > 200 and Survived == 1")` |
| `df.at[r, c]`, `df.iat[i, j]` | a single value | fast scalar access |

Combine conditions with `&`, `|`, `~` and parentheses, not `and`/`or`.

**Copy-on-Write.** Since pandas 3.0 every selection behaves like a copy. Chained assignment such as
`df[df.Age > 60]["Fare"] = 0` never modifies `df`. Write `df.loc[df.Age > 60, "Fare"] = 0` instead.

## Notebook

[03_selection_and_indexing.ipynb](03_selection_and_indexing.ipynb)

1. Columns, `select_dtypes`, `filter`
2. `.loc`
3. `.iloc`
4. Boolean masks, `isin`, `between`, `query`, `pd.col`
5. `.at` and `.iat`
6. Setting values under Copy-on-Write, `where`
7. `set_index`, `reset_index`, MultiIndex selection, `xs`
