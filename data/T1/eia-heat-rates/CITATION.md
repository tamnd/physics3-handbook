# Citation

U.S. Energy Information Administration, *Electric Power Annual 2025* (data for 2025, released on 21 October 2026), Washington, DC. Table 8.1, "Average Operating Heat Rate for Selected Energy Sources, 2015 through 2025", https://www.eia.gov/electricity/annual/html/epa_08_01.html, and Table 8.2, "Average Tested Heat Rates by Prime Mover and Energy Source, 2015 - 2025", https://www.eia.gov/electricity/annual/html/epa_08_02.html. Accessed on 23 December 2026.

The book reference is `eia2025` in `refs/eia2025.yaml`.

- `extract/operating.csv` is Table 8.1: for each year, the mean operating heat rate of the coal, petroleum, natural gas and nuclear stations, in Btu per kilowatt hour.
- `extract/tested.csv` is Table 8.2: for each year and each kind of plant (steam generator, gas turbine, internal combustion, combined cycle), the mean heat rate tested at full load, by fuel, in Btu per kilowatt hour. "W" is withheld by the EIA, "--" means no such plant.

The uncertainty. The two tables give none, and the extract has no uncertainty column. Each number is a mean over many stations, printed to 1 Btu in about 10 000. The stations report their fuel and their electricity to the EIA, so the number is as good as those reports. The choice of the kind of heat rate matters more than the last digits: Table 8.1 has a year of real running, and Table 8.2 has a test at full load.

The efficiency of a station is $3412.14/\text{heat rate}$, since a kilowatt hour is 3412.14 Btu. The EIA counts the energy of the fuel by its higher heating value. Fetched for Physics 3.0, volume T1, chapter 6, with `fetch.py`.
