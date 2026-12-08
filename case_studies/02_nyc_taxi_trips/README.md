# NYC taxi trips, March 2019

Source: `taxis.csv` from [mwaskom/seaborn-data](https://github.com/mwaskom/seaborn-data), a 6,433-trip
sample of NYC Taxi and Limousine Commission yellow and green cab records. Downloaded to `data/taxis.csv`
on first run.

Questions:

1. What data-quality problems does the sample have?
2. When do trips happen across the week?
3. How do people tip, and does it vary by payment type, borough, cab colour or time?
4. How does speed change through the day?
5. How do airport trips differ from other trips?

Notebook: [nyc_taxi_trips.ipynb](nyc_taxi_trips.ipynb)

Points of technique: data-quality checklist as a Series, ordered weekday categorical, normalising a
weekday-by-hour heatmap by the number of days, restricting tip analysis to card payments because cash
tips are not recorded.
