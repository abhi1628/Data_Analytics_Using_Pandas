# 08. Merge, join and concat

| Function | Combines by | SQL equivalent |
|---|---|---|
| `pd.concat` | stacking rows or columns | `UNION ALL` |
| `merge` | column values | `JOIN ... ON` |
| `join` | index | `JOIN` on a key column |
| `merge_asof` | nearest earlier key | as-of / point-in-time join |

`how=` picks the join type: `inner` (matching keys only), `left`, `right`, `outer` (all keys), `cross`
(every combination).

Merges go wrong quietly. Two arguments catch most problems:

- `validate="one_to_one" | "one_to_many" | "many_to_one"` raises if keys are duplicated where they
  should not be, which otherwise multiplies rows.
- `indicator=True` adds `_merge` (`both`, `left_only`, `right_only`), which shows unmatched keys and
  makes anti-joins easy.

Check row counts before and after every merge.

## Notebook

[08_merge_join_concat.ipynb](08_merge_join_concat.ipynb)

1. `concat` on rows and columns, `keys`
2. Inner, left, outer and cross merges
3. `left_on`/`right_on`, suffixes
4. `validate` and `indicator`
5. `join` on the index
6. `merge_asof` for trades and quotes
7. Joining four related retail tables; anti-join, semi-join, aggregate-then-merge

See also [case study 03](../case_studies/03_gdp_and_population) for joins on real, messy data.
