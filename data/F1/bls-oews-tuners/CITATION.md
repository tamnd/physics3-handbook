# How to cite the data

U.S. Bureau of Labor Statistics (2026). Occupational Employment and Wage Statistics, May 2025 estimates, occupation 49-9063 Musical Instrument Repairers and Tuners, employment and its relative standard error, for the nation and for metropolitan statistical areas. Public API version 1, https://api.bls.gov/publicAPI/v1/timeseries/data/, queried on 2026-12-22.

U.S. Census Bureau (2025). Annual Resident Population Estimates for Metropolitan and Micropolitan Statistical Areas, Vintage 2024 (cbsa-est2024-alldata.csv), https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/metro/totals/, downloaded on 2026-12-22, with the SHA-256 that `fetch.py` checks. The population of the nation is from NST-EST2024-ALLDATA.csv of the same vintage.

The extract has one row for the nation and one for each of the 11 largest metro areas that have a published value: the population on 1 July 2024, the employment of May 2025 (employees only, rounded to 10) and its relative standard error in percent.

In the book: `refs/bls2026.yaml` and `refs/census2025.yaml`.
