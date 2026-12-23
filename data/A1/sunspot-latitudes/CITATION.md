# How to cite the data

D. H. Hathaway, Royal Observatory, Greenwich - USAF/NOAA Sunspot Data, NASA/Marshall Solar Physics, https://solarscience.msfc.nasa.gov/greenwch.shtml. Read on 22 December 2026 from https://solarscience.msfc.nasa.gov/greenwch/: the files g1874.txt to g2016.txt, format.txt and MissingDays.txt, and bflydata.txt for a check. The data and the butterfly diagram made from them are described in D. H. Hathaway, "The Solar Cycle", Living Reviews in Solar Physics 12, 4 (2015), doi:10.1007/lrsp-2015-4.

NOAA Space Weather Prediction Center and US Air Force, Solar Region Summaries, from the archive of NOAA NCEI, https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/. Read on 22 December 2026: one file a day, YYYY/MM/YYYYMMDDSRS.txt, from 1 January 2015 to 30 November 2026.

The NASA copy runs from May 1874 to 2 October 2016. Hathaway continues the files on his own site, http://solarcyclescience.com/activeregions.html, which states no licence, so this data set does not use it. It reads the SRS instead, which are the source of Hathaway's files since 1977.

In the 2015-2016 rotations (2158 to 2181), where both sources exist, the total areas agree to 0.2 per cent. The SRS files have some flaws:

- 14 days have no file.
- Two files are empty (2019-08-04 and 2019-08-07).
- Two locations are mistyped. On 2024-08-11, S76W64 for region 3774 is corrected to S06. On 2024-10-19, the latitude N15 of N15W0* is kept.

The sunspot areas of the two eras are not on one scale. As Hathaway does, fetch.py multiplies the areas from 1977 on (USAF/NOAA) by 1.4, to put them on the scale of the Greenwich areas.

`extract/butterfly-cr.csv` has a first line starting with `#`, then one row for each Carrington rotation from 276 (from 24 May 1874) to 2317 (to November 2026), 2042 rows. The columns are:

- `cr`: the number of the rotation.
- `mid_year`: the middle of the rotation, as a decimal year.
- 60 columns named `-59`, `-57`, ..., `-1`, `+1`, ..., `+59`: one for each latitude bin, named by its centre in degrees (north positive).

The bins are 2 degrees wide in absolute latitude, so `-1` is the bin from 0 to 2 degrees south. A spot at latitude 0 gives half its area to each of `-1` and `+1`. Each cell is the mean daily area of the spots whose groups lie in the bin, in millionths of the visible hemisphere, corrected for foreshortening and rounded to the unit. An empty cell means less than 0.5. The mean daily area is the sum of the areas of the groups over all the days of the rotation, divided by the number of days with observations. A group is counted once on each day it is seen, at the latitude given for that day. Each day goes to the rotation that holds its noon (UT).

`extract/rotations.csv` has one row for each rotation from 276 to 2317, including those without spots. The columns are:

- `cr`.
- `start_date`: the day on which the rotation starts, from the formula of Meeus, Astronomical Algorithms, chapter 29.
- `mid_year`.
- `n_days`: the days of the rotation with observations.
- `area_uhem`: the total mean daily area over all latitudes.
- `area_north_uhem` and `mean_lat_north_deg`: the area in the northern hemisphere and its area-weighted mean latitude, empty if there is none.
- `area_south_uhem` and `mean_lat_south_deg`: the same for the south.
- `source`: NASA to 2181, SRS from 2182.

To 2181 the total areas agree with those of the file bflydata.txt of Hathaway: to about 1 per cent in half of the rotations with more than 500 millionths, and to 6 per cent in 95 per cent of them.

In the book: `refs/msfc2026.yaml`, `refs/swpc2026srs.yaml` and `refs/hathaway2015.yaml`.
