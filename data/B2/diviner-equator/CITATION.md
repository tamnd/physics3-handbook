# How to cite the data

J.-P. Williams (producer), Diviner Lunar Radiometer Experiment, Lunar Reconnaissance Orbiter, global cumulative products, data set LRO-L-DLRE-5-GCP-V1.0, NASA Planetary Data System, Geosciences Node, <https://pds-geosciences.wustl.edu/lro/urn-nasa-pds-lro_diviner_derived1/data_derived_gcp/>. Read on 28 December 2026: the files `global_cumul_avg_cyl_00n10n_002.tab` (SHA-256 d333fc13b605beff4d977bd78299d3dd4c98905ea9008f69f4ee45073d7bedea) and `global_cumul_avg_cyl_10s00s_002.tab` (SHA-256 b47dd7ee7fe90ade46e376b4aa62bf153e8a9f2aeecd3593a32f3a514d61d981), 156 211 313 bytes each, with their labels.

The paper: J.-P. Williams, D. A. Paige, B. T. Greenhagen and E. Sefton-Nash, "The global surface temperatures of the Moon as measured by the Diviner Lunar Radiometer Experiment", Icarus 283, 300-325 (2017), doi:10.1016/j.icarus.2016.08.012 (`refs/williams2017moon.yaml`). The labels of the files name it.

The files hold the mean of all nadir observations from 5 July 2009 to 1 April 2015, in bins of 0.5 degree of latitude and longitude and 0.25 hour of local time. The bolometric temperature `tbol` is the temperature of a black body that sends out the same infrared power as the ground in the seven channels of Diviner.

## The file of extract/

`equator-diurnal.csv` starts with a line of comment. Its columns are:

- `local_time_h`: the middle of a bin of local time, in hours; 0 is midnight and 12 noon.
- `tbol_K`: the mean bolometric temperature of all bins of the two files with a latitude within 5 degrees of the equator and an observation, in K, at 0.1 K.
- `bins`: the number of bins of latitude and longitude in that mean, from 6 745 to 9 422 of the 14 400 bins of the band.

Used in B2, Chapter 2, Section 3: the temperature of the equator of the Moon through its day and night, its mean and the fourth root of the mean of its fourth power.
