# pandas cheat sheet

For pandas 3.1. Notebook numbers in brackets point to the full explanation.

## Load and save [02]

```python
df = pd.read_csv("f.csv", usecols=[...], dtype={"c": "category"}, parse_dates=["d"], na_values=["n/a"])
df = pd.read_excel("f.xlsx", sheet_name=None)            # dict of all sheets
df = pd.read_parquet("f.parquet", columns=[...], filters=[("c", "==", "x")])
df = pd.json_normalize(records, record_path="items", meta=["id"])
df = pd.read_sql("SELECT ... WHERE x > ?", con, params=(10,))
df.to_parquet("f.parquet"); df.to_csv("f.csv", index=False)
```

## Inspect [01, 11]

```python
df.shape; df.dtypes; df.info(memory_usage="deep"); df.describe(include="all")
df.head(); df.sample(5); df["c"].value_counts(normalize=True); df.nunique(); df.isna().sum()
```

## Select [03]

```python
df["c"]; df[["a", "b"]]
df.loc[row_labels, col_labels]; df.iloc[0:5, -2:]
df.loc[df["x"] > 0, "y"]; df[df["c"].isin(["a", "b"])]; df.query("x > @v and c == 'a'")
df.loc[pd.col("x") > 0]                                   # 3.0
df.select("a", z=pd.col("x") * 2)                         # 3.1
df.loc[mask, "y"] = 0                                     # the only way to set a subset (Copy-on-Write)
```

## Clean [04, 05, 06]

```python
df = df.drop_duplicates(subset=["id"]).dropna(subset=["key"])
df = df.fillna({"a": 0, "b": df["b"].median()})
df["n"] = pd.to_numeric(df["n"], errors="coerce")
df["d"] = pd.to_datetime(df["d"], format="%Y-%m-%d", errors="coerce")
df["s"] = df["s"].str.strip().str.title().replace({"Bombay": "Mumbai"})
df["c"] = df["c"].astype("category")
df.columns = df.columns.str.strip().str.lower().str.replace(r"\W+", "_", regex=True)
```

## Transform [01, 16, 18]

```python
df = df.assign(total=pd.col("qty") * pd.col("price"), month=lambda d: d["ts"].dt.to_period("M"))
df["band"] = pd.cut(df["x"], [0, 10, 100], labels=["low", "high"])
df["size"] = df["x"].case_when([(df["x"] > 100, "big"), (df["x"] > 10, "mid"), (df["x"].notna(), "small")])
df = df.pipe(my_cleaning_function)
```

## Group [07, 10]

```python
df.groupby("k").agg(n=("id", "size"), total=("v", "sum"), avg=("v", "mean"))
df.groupby(["a", "b"], as_index=False)["v"].sum()
df["share"] = df["v"] / df.groupby("k")["v"].transform("sum")
df.sort_values("v", ascending=False).groupby("k").head(3)      # top 3 per group
df.groupby([pd.Grouper(key="ts", freq="ME"), "k"])["v"].sum()
```

## Combine [08]

```python
a.merge(b, on="key", how="left", validate="many_to_one", indicator=True)
pd.concat([a, b], ignore_index=True)
a.join(b, how="left")                                     # on the index
pd.merge_asof(trades, quotes, on="time", by="ticker")
```

## Reshape [09, 10]

```python
df.pivot_table(index="r", columns="c", values="v", aggfunc="sum", margins=True)
df.melt(id_vars="id", var_name="var", value_name="val")
s.unstack("level"); df.stack()
pd.crosstab(df["a"], df["b"], normalize="index")
df.explode("list_col")
```

## Time [12, 13]

```python
ts = df.set_index("date").sort_index()
ts.loc["2024-06"]; ts.resample("W").sum(); ts.asfreq("D")
ts["v"].rolling(7).mean(); ts["v"].rolling("30D").mean(); ts["v"].ewm(span=10).mean()
ts["v"].shift(1); ts["v"].pct_change(12); ts["v"].cummax()
```

## Plot and report [14, 15]

```python
ax = df.plot.barh(x="name", y="v"); ax.set_xlabel("..."); plt.show()
df.style.format({"v": "{:,.0f}"}).background_gradient()
df.to_markdown(); df.to_excel("report.xlsx")
```

## pandas 3 reminders [17]

- Copy-on-Write: no chained assignment; `inplace` on a column does nothing; reassign.
- Text columns are `str`, not `object`: test with `pd.api.types.is_string_dtype`.
- Datetimes default to microsecond resolution: `.dt.as_unit("ns")` before integer conversion.
- `inplace=True` is deprecated for `drop`, `rename`, `set_index`, `sort_values`, `dropna` and others (3.1).
- Frequency aliases: `ME`, `QE`, `YE`, `h`, `min`, `s`.
