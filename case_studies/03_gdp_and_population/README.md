# GDP, population and regions

Sources (GitHub [datasets](https://github.com/datasets) organisation):
[gdp](https://github.com/datasets/gdp), [population](https://github.com/datasets/population) (World Bank
indicators, current US$ and people) and [country-codes](https://github.com/datasets/country-codes) (ISO
codes with UN regions). Downloaded to `data/` on first run.

Questions:

1. Do the three sources line up, and what does not match?
2. Which countries have the highest and lowest GDP per person?
3. How has each region's share of world GDP changed since 1990?
4. Which large countries grew fastest since 2000?

Notebook: [gdp_and_population.ipynb](gdp_and_population.ipynb)

Points of technique: `merge(validate=..., indicator=True)`, anti-joins to list unmatched keys,
separating World Bank aggregates from countries, population-weighted vs unweighted averages, compound
annual growth rates, indexing series to a base year.
