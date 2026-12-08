# Case studies

End-to-end analyses on public data. Each notebook downloads its data on the first run into a `data/`
folder next to it (ignored by git) and reads the local copy afterwards.

| Case study | Data | Size | Main techniques |
|---|---|---|---|
| [01_co2_emissions](01_co2_emissions) | Our World in Data CO2 dataset, 1750-2025 | ~15 MB | filtering aggregates, `groupby`, `pivot_table`, `melt`, `rolling`, `pct_change` |
| [02_nyc_taxi_trips](02_nyc_taxi_trips) | NYC TLC taxi trip sample, March 2019 | ~0.9 MB | data-quality checks, datetimes, categoricals, heatmaps, `crosstab` |
| [03_gdp_and_population](03_gdp_and_population) | World Bank GDP and population, ISO country codes | ~1.3 MB | validated merges, anti-joins, weighted aggregation, growth rates |

Each notebook ends with a Findings section written from the numbers it produced.
