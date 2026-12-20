# Hourly sea level at Boston, January 2025

The file of `extract/` is a **measurement**, not a simulation. It holds the verified hourly heights of the tide gauge of the NOAA Center for Operational Oceanographic Products and Services (CO-OPS) at station 8443970, Boston, Massachusetts, for 1 to 31 January 2025: 744 hours, in metres above mean sea level (the station datum MSL), with times in UTC. `fetch.py` read them through the CO-OPS data API on 18 December 2026. The data are in the public domain in the United States (LICENSE.md), and CITATION.md says how to cite them.

- `extract/hourly.csv`: one row for each hour. The columns are `time_utc` (the start of the hour, UTC), `height_m` (the height above mean sea level of the station, in m) and `sigma_m` (the standard deviation that NOAA gives with each height, in m).

The mean of the 744 heights is 0.072 m: January 2025 was a little above the mean sea level of the datum epoch. M1, Chapter 13 fits the tide periods to the record (`fig:tide-gauge-record`). M2, Chapter 9 takes its spectrum (`sec:fou-tides`) with `sims/M2/fourier`. One month separates the lines of the tide only when they are more than about two bins of 1/(31 d) apart with the Hann window: M2 and S2 barely, N2 and M2 not.

Run `python fetch.py` (standard library only) to fetch the files again; `SHA256SUMS` checks them.
