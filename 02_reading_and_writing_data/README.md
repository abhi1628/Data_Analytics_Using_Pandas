# 02. Reading and writing data

Every reader has a matching writer: `read_csv`/`to_csv`, `read_excel`/`to_excel`, `read_json`/`to_json`,
`read_sql`/`to_sql`, `read_parquet`/`to_parquet`.

Choosing a format:

| Format | Good for | Watch out for |
|---|---|---|
| CSV | exchange with any tool | no types: dates and categories must be re-parsed; regional decimal and separator settings |
| Excel | business users, several sheets | slow; needs `openpyxl` |
| JSON | APIs, nested data | `orient` decides the layout; use `json_normalize` for nesting |
| SQL | data already in a database | push filtering and aggregation into the query |
| Parquet | analytics storage, repeated reads | binary; needs `pyarrow` |

Reading tips: load only needed columns (`usecols`), set `dtype` up front, use `parse_dates`, treat
sentinel strings as missing (`na_values`), and stream large files with `chunksize`.
`dtype_backend="pyarrow"` returns Arrow-backed columns.

## Notebook

[02_reading_and_writing_data.ipynb](02_reading_and_writing_data.ipynb)

1. CSV options: `usecols`, `dtype`, `index_col`, `sep`, `decimal`, `thousands`, `na_values`, `parse_dates`
2. Excel: one sheet, all sheets, writing several sheets with `ExcelWriter`
3. JSON: `orient="records"`, JSON Lines, `json_normalize`
4. SQL with SQLite and query parameters
5. Parquet and the Arrow backend
6. Aggregating a file in chunks
7. CSV vs Parquet size and speed on 300,000 rows
8. Realistic files: dated CSV, a multi-sheet Excel report, nested API JSON, Parquet with row filters
