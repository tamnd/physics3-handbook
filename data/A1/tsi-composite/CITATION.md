# How to cite the data

Community-Consensus TSI Composite (SIST team), made by G. Kopp on 21 March 2025 with the method of T. Dudok de Wit, G. Kopp, C. Fröhlich and M. Schöll, "Methodology to create a new total solar irradiance record: Making a composite out of multiple data records", Geophysical Research Letters 44, 1196-1203 (2017), doi:10.1002/2016GL071866. https://spot.colorado.edu/~koppg/TSI/. Read on 22 December 2026 from https://spot.colorado.edu/~koppg/TSI/TSI_Composite-SIST.txt.

The composite combines NIMBUS7/ERB, ACRIM1, ACRIM2, ERBE, VIRGO, ACRIM3, SORCE/TIM, PREMOS, TCTE/TIM, TSIS-1/TIM and FY-3E. Its level is set by the instruments: the source says that the composite "is offset 0.350 W m^-2 to the weighted mean of the included instruments", the mean weighted by the uncertainties of the instruments. Its uncertainties are statistical only. They leave out the absolute uncertainty and the long-term stability, which is about 15 ppm a year.

ROB TSI composite, S. Dewitte, Royal Observatory of Belgium (SIDC). https://www.sidc.be/observations/space-based-timelines/tsi. Read on 22 December 2026 from https://www.sidc.be/users/stevend/ROB_TSI_composite_latest.txt. It is described in:

- S. Dewitte and S. Nevens, "The Total Solar Irradiance Climate Data Record", The Astrophysical Journal 830, 25 (2016), doi:10.3847/0004-637X/830/1/25.
- S. Dewitte, J. Cornelis and M. Meftah, "Centennial Total Solar Irradiance Variation", Remote Sensing 14, 1072 (2022), doi:10.3390/rs14051072.

The ROB composite is on the scale of the ROB radiometers. Over the 16811 days they share, it lies 1.717 W/m^2 above the community composite (standard deviation 0.221 W/m^2).

The data of the single instruments (SORCE/TIM, TSIS-1/TIM) are not in the set. lasp.colorado.edu (LISIRD) did not answer on 22 December 2026, and the copies at NASA GES DISC need an Earthdata login. The NOAA NCEI TSI Climate Data Record was not used, because it is a model (NRLTSI2), not a measurement.

`extract/tsi-daily-1978-2001.csv` (16 November 1978 to 31 December 2001) and `extract/tsi-daily-2002-2025.csv` (1 January 2002 to 1 March 2025) hold the community composite, one row a day with no gaps. A line starting with `#` comes first. The columns are:

- `date`: the UT day.
- `tsi_W_m2`: the daily TSI at 1 au, in W/m^2.
- `unc_W_m2`: the 1-sigma statistical uncertainty, in W/m^2.

`extract/tsi-daily-rob-2003-2026.csv` holds the ROB composite from 1 January 2003 to 17 December 2026. The columns are `date` and `tsi_W_m2`, rounded to 0.001 W/m^2. Days missing in the source are left out; there are gaps from October 2023 on.

`extract/tsi-monthly.csv` has one row per month from November 1978 to December 2026. The columns are:

- `year`, `month`, and `decimal_year` (the middle of the month).
- `tsi_ccc_W_m2` and `n_ccc`: the mean of the daily values of the community composite and the number of days used.
- `tsi_rob_W_m2` and `n_rob`: the same for the ROB composite.

A month with no data has empty means and a count of 0. November 1978 has 15 days.

In the book: `refs/kopp2025tsi.yaml`, `refs/dudokdewit2017.yaml`, `refs/dewitte2016.yaml` and `refs/dewitte2022.yaml`.
