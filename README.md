# Data Analytics Using Pandas

A complete, hands-on pandas course: 19 topic folders from the first DataFrame to reporting and
performance, a tips-and-tricks collection for modern pandas, 23 exercises with solutions, three
end-to-end case studies on public data, and a one-page [cheat sheet](cheatsheet.md).

Every folder has a README with a short explanation and a table of contents. Every notebook has been
executed, so the outputs are real. Written for pandas 3.1 and Python 3.11+; pandas 2.x/3.x behaviour
(Copy-on-Write, the `str` dtype, datetime resolution, `pd.col`, `DataFrame.select`) is used throughout.

## Contents

| # | Topic | Covers |
|---|---|---|
| 01 | [Series and DataFrame](01_series_and_dataframe) | creating, inspecting, adding and dropping columns, sorting |
| 02 | [Reading and writing data](02_reading_and_writing_data) | CSV, Excel, JSON, SQL, Parquet, chunks, nested API data |
| 03 | [Selection and indexing](03_selection_and_indexing) | `[]`, `loc`, `iloc`, masks, `query`, setting values |
| 04 | [Cleaning and missing data](04_cleaning_and_missing_data) | missing values, duplicates, text fixes, outliers, a messy export |
| 05 | [Dtypes and categoricals](05_dtypes_and_categoricals) | conversions, nullable types, `str`, `category`, Arrow |
| 06 | [String and datetime operations](06_string_and_datetime_ops) | `.str`, regex, `to_datetime`, `.dt`, time zones |
| 07 | [GroupBy and aggregation](07_groupby_and_aggregation) | `agg`, named aggregation, `transform`, `filter`, sales analysis |
| 08 | [Merge, join and concat](08_merge_join_concat) | join types, `validate`, `indicator`, anti-joins, `merge_asof` |
| 09 | [Pivot and reshape](09_pivot_and_reshape) | `pivot_table`, `melt`, `stack`, `crosstab`, `explode` |
| 10 | [MultiIndex](10_multiindex) | hierarchical rows and columns, `IndexSlice`, `xs`, levels |
| 11 | [Statistics and sampling](11_statistics_and_sampling) | `describe`, quantiles, ranks, correlation, `qcut`, bootstrap |
| 12 | [Window functions](12_window_functions) | `rolling`, `expanding`, `ewm`, `shift`, stock returns |
| 13 | [Time series](13_time_series) | `DatetimeIndex`, `resample`, `asfreq`, periods, lags, weather |
| 14 | [Visualization](14_visualization) | pandas plotting, matplotlib, heatmaps |
| 15 | [Styling and reporting](15_styling_and_reporting) | display options, `Styler`, Markdown/HTML/Excel reports |
| 16 | [Performance](16_performance) | vectorization, memory, reading less, Copy-on-Write |
| 17 | [pandas 2.x and 3.x](17_pandas_2_and_3) | what changed and how to update older code |
| 18 | [Tips and tricks](18_tips_and_tricks) | method chaining, `pipe`, `pd.col`, `select`, Arrow accessors and more |
| 19 | [From pandas to scikit-learn](19_pandas_to_scikit_learn) | advertising regression, iris, Titanic |

| | |
|---|---|
| [Exercises](exercises) | 23 exercises on topics 01-13, with executed solutions |
| [Case studies](case_studies) | CO2 emissions (Our World in Data), NYC taxi trips, GDP and population (World Bank) |
| [Cheat sheet](cheatsheet.md) | the most used commands on one page |
| [Data](data) | bundled datasets and their sources |

## Getting started

```bash
git clone https://github.com/abhi1628/Data_Analytics_Using_Pandas.git
cd Data_Analytics_Using_Pandas
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Topic notebooks and exercises run offline. Case studies download their data (1 to 15 MB) on the first run.

To re-run every notebook from the command line:

```bash
find . -name "*.ipynb" -not -path "*/.ipynb_checkpoints/*" -exec \
    jupyter nbconvert --to notebook --execute --inplace {} \;
```

## Data

[data/](data) holds everything the topic notebooks need (about 1 MB):

- the original datasets: advertising, drinks by country, iris, Titanic
- five small real datasets in `data/real/`: Palmer penguins, auto MPG, airline passengers, Seattle
  weather, monthly stock prices
- a synthetic online store in `data/retail/`: customers, products, orders and order lines as CSV, plus
  the same data as Parquet, an Excel report, a nested JSON API response and a deliberately messy export

See [data/README.md](data/README.md) for sources, licences and the retail data model.

## Suggested order

1. 01-09 in order: the core of pandas.
2. 10-13 as needed: MultiIndex, statistics, windows, time series.
3. 14-16: presenting results and making code fast.
4. 17-18: modern pandas, useful for anyone updating older code.
5. Exercises after 09 or 13, then the case studies.
6. 19 when moving on to machine learning.

## Changes

See [CHANGES.md](CHANGES.md) for the restructure, the bugs fixed in the original notebooks, and what
each release added.

## License

[MIT](LICENSE)
