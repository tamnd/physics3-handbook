# How to cite the data

Source: WDC-SILSO, Royal Observatory of Belgium, Brussels. F. Clette and L. Lefèvre, SILSO Sunspot Number V2.0, World Data Center SILSO, Royal Observatory of Belgium (2015), doi:10.24414/qnza-ac80. https://www.sidc.be/SILSO/. Read on 22 December 2026 from https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv, https://www.sidc.be/SILSO/DATA/SN_ms_tot_V2.0.csv, https://www.sidc.be/SILSO/DATA/SN_y_tot_V2.0.csv and https://www.sidc.be/SILSO/cyclesminmax.

Version 2.0 of the series replaced the old Zurich series on 1 July 2015; its corrections are described in F. Clette and L. Lefèvre, "The New Sunspot Number: Assembling All Corrections", Solar Physics 291, 2629-2651 (2016), doi:10.1007/s11207-016-1014-y. Version 2.0 drops the factor 0.6 of the old series, so its values are about 1/0.6 times the old ones.

`extract/sn-monthly.csv` has one row per month from January 1749 to November 2026 (3335 rows): `year`, `month`, `decimal_year` (the middle of the month, as SILSO gives it), `sn` (the monthly mean total sunspot number), `sd` (the standard deviation of the daily values that make the mean, from 1818; empty before), `n_obs` (the number of observations that make the mean, from 1818; empty before) and `provisional` (1 if SILSO marks the value as provisional, 0 if definitive; the months from July 2026 are provisional).

`extract/sn-smoothed.csv` has the 13-month smoothed monthly sunspot number (the tapered running mean of SILSO, with weights 1/2 on the first and last of the 13 months), from July 1749 to May 2026; the first and last six months have none. Columns `year`, `month`, `decimal_year`, `sn_smoothed`.

`extract/sn-yearly.csv` has one row per year from 1700 to 2025: `year` (the middle of the year, 1700.5 to 2025.5), `sn` (the yearly mean total sunspot number), `sd`, `n_obs` (empty before 1818) and `provisional` (as above).

`extract/sn-cycles.csv` is the table of SILSO of the minima and maxima of cycles 1 to 25, from the 13-month smoothed series: `cycle`, `min_year`, `min_month`, `min_sn_smoothed` (the minimum that starts the cycle), `max_year`, `max_month`, `max_sn_smoothed`, and two columns that fetch.py computes from them: `rise_years` (minimum to maximum) and `length_years` (this minimum to the next one; empty for cycle 25, which has not ended). In three months the table and the smoothed file differ by 0.1 (cycle 3 maximum, 264.2 against 264.3; cycle 7 minimum, 0.1 against 0.2; cycle 16 minimum, 9.3 against 9.4); the extract keeps the table. The mean length of cycles 1 to 24 is 11.03 years (standard deviation 1.16 years, from 9.00 to 13.58 years).

In the book: `refs/silso2026.yaml` and `refs/clette2016.yaml`.
