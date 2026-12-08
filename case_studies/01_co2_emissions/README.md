# CO2 emissions by country

Source: [owid/co2-data](https://github.com/owid/co2-data) (Our World in Data, CC BY 4.0), based on the
Global Carbon Project. Downloaded to `data/owid-co2-data.csv` on first run.

Questions:

1. How have global fossil CO2 emissions changed since 1950?
2. Who emits the most today, in total and per person?
3. How does each country's current share compare with its share of all emissions since 1750?
4. How has the fuel mix of the five largest emitters changed since 1990?
5. Which large economies grew GDP while cutting emissions (2005-2022)?

Notebook: [co2_emissions.ipynb](co2_emissions.ipynb)

Points of technique: separating country rows from aggregate rows before summing, reading 17 of 79
columns with `usecols`, `melt` + `pivot_table` to compute fuel shares, comparing two years with a
column MultiIndex.
