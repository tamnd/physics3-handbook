# How to cite the data

IERS Earth Orientation Centre (Paris Observatory, SYRTE), EOP (IERS) 20 C04: Earth orientation parameters consistent with ITRF 2020, daily at 0h UTC, 1962 to now, file eopc04.1962-now (version 4 of the C04 2020 solution, last day 2026-11-18). https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now. Accessed 18 December 2026. The series is described in https://hpiers.obspm.fr/eoppc/eop/eopc04/readme.

The method of the C04 series: C. Bizouard, S. Lambert, C. Gattano, O. Becker, J.-Y. Richard, The IERS EOP 14C04 solution for Earth orientation parameters consistent with ITRF 2014, Journal of Geodesy 93 (2019) 621-633, doi 10.1007/s00190-018-1186-3.

The uncertainty. The last column of the C04 file is the standard error of the excess length of each day, and the extract keeps it as `err_ms` in `lod_5day.csv`. It is 1.4 ms in the first years of the series, 0.7 ms in the 1970s, and a few hundredths of a millisecond from about 1990 on. The median is 0.03 ms in the 1990s, 0.025 ms in the 2000s, 0.05 ms in the 2010s and 0.025 ms since 2020. The monthly means of `lod_monthly.csv` have no error column. Since the 1980s the tides of a few tenths of a millisecond (see `fetch.py`) scatter the daily values more than their errors do.

In the book: `refs/iers-eop20c04.yaml`.
