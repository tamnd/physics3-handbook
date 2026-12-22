# How to cite the data

Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/). The file of the annual means at Mauna Loa, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt, and the file of the monthly means, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt, both created on 16 December 2026 and fetched on 22 December 2026. This is the reference text that the trends page of NOAA GML asks for.

The early record: C. D. Keeling, R. B. Bacastow, A. E. Bainbridge, C. A. Ekdahl, P. R. Guenther, L. S. Waterman and J. F. S. Chin, Atmospheric carbon dioxide variations at Mauna Loa Observatory, Hawaii, Tellus 28, 538-551 (1976), doi:10.3402/tellusa.v28i6.11322.

The extract keeps the years 1959 to 2025. Each value is the mean over a year of the mole fraction of carbon dioxide in dry air, in micromol/mol (ppm). These are measurements, not the output of a model. The file gives each yearly mean the standard uncertainty 0.12 micromol/mol: the standard deviation of the differences of the yearly means that NOAA and Scripps find independently. The data to April 1974 are from Scripps. From December 2022 to 4 July 2023, after the eruption of Mauna Loa, the measurements are from a site at the Maunakea Observatories, about 21 miles to the north. NOAA may revise the last year and, rarely, earlier years.

The monthly extract keeps the 120 months from January 2015 to December 2024. Each value is the mean of the daily means of a month, corrected to the middle of the month, in micromol/mol. The file gives each monthly mean its own standard uncertainty, from 0.08 to 0.51 micromol/mol (0.23 on average), which comes from the scatter of the daily means and the number of days. No month of the extract was filled in by interpolation. The Maunakea months above lie inside this window.

In the book: `refs/noaagml2026.yaml` and `refs/keeling1976.yaml`.
