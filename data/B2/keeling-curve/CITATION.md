# How to cite the data

Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/). The file of the monthly means at Mauna Loa, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt, and the file of the annual means, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt, both created on 16 December 2026 and fetched on 28 December 2026. This is the reference text that the trends page of NOAA GML asks for.

The early record: C. D. Keeling, R. B. Bacastow, A. E. Bainbridge, C. A. Ekdahl, P. R. Guenther, L. S. Waterman and J. F. S. Chin, Atmospheric carbon dioxide variations at Mauna Loa Observatory, Hawaii, Tellus 28, 538-551 (1976), doi:10.3402/tellusa.v28i6.11322.

The monthly extract keeps all 814 months from March 1958 to December 2025. Each value is the mean of the daily means of a month, corrected to the middle of the month, as the mole fraction of carbon dioxide in dry air in micromol/mol (ppm). The file also gives the value with the mean cycle of the seasons removed, the number of days, their standard deviation and the uncertainty of the monthly mean. The 194 months from March 1958 to April 1974 are from Scripps, and the file carries no count of days or uncertainty for them (the value -1 or -0.99 in the extract). Two later months, December 1975 and April 1984, were filled in by interpolation; the file marks them by a negative uncertainty. From December 2022 to 4 July 2023, after the eruption of Mauna Loa, the measurements are from a site at the Maunakea Observatories, about 21 miles to the north.

The annual extract keeps the years 1959 to 2025, with the standard uncertainty 0.12 micromol/mol that the file gives each yearly mean. These are measurements, not the output of a model. NOAA may revise the last year and, rarely, earlier years.

In the book: `refs/noaagml2026.yaml` and `refs/keeling1976.yaml`. Used in B2 Chapter 3 (the opening figure, the rise and the cycle of the seasons, and the column of carbon dioxide). F3 keeps a shorter extract of the same files as data/F3/mauna-loa-co2.
