# Licence of the data

The sunspot numbers are published by the World Data Center SILSO (Sunspot Index and Long-term Solar Observations) of the Royal Observatory of Belgium, Brussels. SILSO has an open data policy (https://www.sidc.be/SILSO/legal): its data are under the Creative Commons licence Attribution-NonCommercial 4.0 International (CC BY-NC 4.0), https://creativecommons.org/licenses/by-nc/4.0/, and it asks that every publication that uses them, a book included, credit WDC-SILSO, as "Source: WDC-SILSO, Royal Observatory of Belgium, Brussels, DOI: https://doi.org/10.24414/qnza-ac80". The book must print that credit where it uses the data.

The repository does not keep the files of SILSO. `fetch.py` downloads them into a cache and keeps the columns that the extract lists, up to November 2026.

The files `extract/sn-monthly.csv`, `extract/sn-smoothed.csv`, `extract/sn-yearly.csv` and `extract/sn-cycles.csv` are under CC BY-NC 4.0, with the credit WDC-SILSO, Royal Observatory of Belgium, Brussels. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
