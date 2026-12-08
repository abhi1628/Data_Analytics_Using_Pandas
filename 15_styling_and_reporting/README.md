# 15. Styling and reporting

**Display options** control how DataFrames print: `pd.set_option("display.max_columns", 50)`, or
temporarily with `pd.option_context(...)`. `pd.describe_option("display")` lists them.

**`df.style`** returns a `Styler`, which changes presentation without changing the data:

| Method | Effect |
|---|---|
| `format({"col": "{:,.0f}"})` | number formats per column |
| `highlight_max`, `highlight_min`, `highlight_null` | colour extreme or missing values |
| `background_gradient(cmap=...)` | heatmap colouring |
| `bar(subset=...)` | in-cell bar charts |
| `apply(func, axis=...)` / `map(func)` | custom CSS rules per column/row or per cell |
| `hide(axis="index")`, `set_caption(...)` | layout |
| `to_html`, `to_excel`, `to_latex` | export with styles |

Plain exports: `to_markdown()` (needs `tabulate`), `to_html()`, `to_latex()`, `to_excel()`. For
Excel, the openpyxl worksheet from `ExcelWriter.sheets[name]` sets column widths, number formats and
frozen panes.

## Notebook

[15_styling_and_reporting.ipynb](15_styling_and_reporting.ipynb), a category sales report from the retail data.

1. Display options and `option_context`
2. Number formats with `Styler.format`
3. Highlighting, colour scales, custom rules
4. Bars, captions, hidden index
5. Markdown, HTML and LaTeX export
6. A formatted multi-sheet Excel report
