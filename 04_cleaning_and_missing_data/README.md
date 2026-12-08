# 04. Cleaning and missing data

Missing values appear as `NaN` (float and `str` columns), `NaT` (datetimes) or `pd.NA` (nullable
dtypes). `isna`/`notna` detect all of them.

Typical cleaning steps, in order:

1. **Measure** what is missing (`isna().mean()`), and why if possible.
2. **Decide per column:** drop the column (mostly empty, as with Titanic `Cabin`), drop rows (few
   missing), or impute.
3. **Impute sensibly:** median for skewed numbers, mode for categories, group-wise values via
   `groupby().transform()`, interpolation for ordered data. Keep an indicator column if the fact of
   missingness may matter.
4. **Fix types and text:** `to_numeric(errors="coerce")`, `str.strip().str.title()`, mapping synonyms.
5. **Remove duplicates** (`duplicated`, `drop_duplicates(subset=...)`).
6. **Handle outliers:** flag with an IQR rule, cap with `clip`, or investigate.

Wrap the steps in a function built from a method chain so the same cleaning can be re-run on new data.

## Notebook

[04_cleaning_and_missing_data.ipynb](04_cleaning_and_missing_data.ipynb)

1. Finding missing values
2. `dropna` with `subset`, `axis`, `thresh`
3. `fillna` with a dict and group-wise imputation
4. `ffill` and `interpolate`
5. Duplicates
6. Fixing inconsistent text and invalid numbers
7. IQR outliers and `clip`
8. A reusable cleaning function
9. Cleaning a messy customer export end to end, with checks
