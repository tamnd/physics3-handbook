# Licence of the data

Both sources are products of the National Centers for Environmental Information of NOAA, an agency of the federal government of the United States. Works of the federal government are not under copyright in the United States (17 U.S.C. 105). The registry of the NOAA Open Data Dissemination program on AWS states for the ISD files: "NOAA data disseminated through NODD are open to the public and can be used as desired", and asks for attribution. NCEI asks users of IGRA to cite the data set and the paper that CITATION.md names. The reports of the airport are METAR messages, the standard weather reports of airports, exchanged between countries through the World Meteorological Organization and archived by NOAA; the extract keeps measured values, and facts are not under copyright.

- noibai-2024.csv keeps 10 columns of the 16669 METAR reports of 2024: the time, the temperature, the dew point, the pressure QNH, the wind, the gust, the lowest layer of cloud and the present weather. The raw file has many more columns, and the extract does not copy them.
- hanoi-soundings.csv keeps 6 columns of four soundings of Hanoi, every level from the ground up to 70 hPa.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw files are not in the repository: `fetch.py` downloads them from NOAA and writes the extract again.
