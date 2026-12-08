# 11. Descriptive statistics and sampling

| Need | pandas |
|---|---|
| summary table | `describe()`, `describe(include="str")` |
| centre and spread | `mean`, `median`, `std`, `var`, `sem`, `quantile` |
| shape | `skew`, `kurt` |
| counts and shares | `value_counts(normalize=True)`, `crosstab(normalize=...)`, `mode`, `nunique` |
| position | `rank(pct=True)`, `rank(method="min")`, `nlargest` |
| association | `corr()` (Pearson), `corr(method="spearman")`, `corrwith`, `cov` |
| binning | `cut` (fixed edges), `qcut` (equal counts) |
| sampling | `sample(n / frac, random_state)`, `groupby().sample()` for stratified samples |

Pearson correlation measures linear association; Spearman works on ranks and is robust to outliers and
monotonic curves. A bootstrap (resampling with replacement many times) gives a confidence interval for
almost any statistic without distributional assumptions. For formal tests and regression, use SciPy or
statsmodels on data prepared with pandas.

## Notebook

[11_statistics_and_sampling.ipynb](11_statistics_and_sampling.ipynb), using the Palmer penguins and
auto MPG datasets.

1. `describe` and individual statistics, per group
2. Counts, proportions, modes
3. Quantiles, ranks, percentile within group
4. Pearson vs Spearman correlation, `corrwith`, covariance
5. `cut` vs `qcut`
6. Random, stratified and bootstrap sampling
7. Standardising and comparing groups (z-scores, Cohen's d)
