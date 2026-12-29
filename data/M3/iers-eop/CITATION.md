# How to cite the data

IERS Earth Orientation Centre (Paris Observatory, SYRTE), EOP (IERS) 20 C04: Earth orientation parameters consistent with ITRF 2020, daily at 0h UTC, 1962 to now, file eopc04.1962-now (version 4 of the C04 2020 solution, last day 2026-11-28). https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now. Accessed 29 December 2026. The series is described in https://hpiers.obspm.fr/eoppc/eop/eopc04/readme.

The method of the C04 series: C. Bizouard, S. Lambert, C. Gattano, O. Becker, J.-Y. Richard, The IERS EOP 14C04 solution for Earth orientation parameters consistent with ITRF 2014, Journal of Geodesy 93 (2019) 621-633, doi 10.1007/s00190-018-1186-3.

The uncertainty. The columns sig_x and sig_y of the C04 file are the standard errors of the place of the pole on each day, and the extract keeps them as `sig_x_mas` and `sig_y_mas` in `pole_5day.csv`. The median error of x is 30 mas in 1962, 20 mas in 1970, 2 mas in 1980, 0.4 mas in 1990, and 0.07 to 0.08 mas from 2000 to 2020 (0.04 mas in 2026); `fit.json` lists them. From the 1980s on, the errors are far below the size of the wobble (100 mas and more), so the fits and the spectrum do not depend on them. The fits of `fit.json` give no error of their own; the spread of the free period between the parts of the record (432.5 to 434.75 days) shows how well it is known.

In the book: `refs/iers-eop20c04.yaml`.
