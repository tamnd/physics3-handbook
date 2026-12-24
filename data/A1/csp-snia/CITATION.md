# How to cite the data

K. Krisciunas, C. Contreras, C. R. Burns et al., "The Carnegie Supernova Project. I. Third photometry data release of low-redshift type Ia supernovae and other white dwarf explosions", The Astronomical Journal 154, 211 (2017), doi:10.3847/1538-3881/aa8df0. The tables are in VizieR as J/AJ/154/211, read from the mirror at <https://vizier.cfa.harvard.edu/>: `catalog` (tables 1 to 3 of the paper) and `OptPhot` (tables 7 and 8).

## The choice of supernovae

`fetch.py` runs the queries on 2026-12-23 and keeps the supernovae that pass a rule fixed before any fit of their brightness: the subtype "normal"; the date of the maximum in B and both measures of the width given; a redshift of at least 0.015; enough nights near the maximum, before it and two weeks after it; and a colour $B - V$ below 0.1 at the maximum, so that dust dims their light little. This gave 11 supernovae out of 134, with redshifts from 0.0157 to 0.0797.

The magnitude at maximum (`bmax`) is the value at T(Bmax) of a parabola through the B magnitudes within 5 days of it, and `bv_max` the value of a straight line through $B - V$ there. Both are fitted by `fetch.py`, not taken from the paper. The magnitudes are in the natural system of each camera, with no correction for the dust of our Galaxy or of the host galaxy.

## Columns

`snia.csv`:

- `sn`, `host`, `morph`: the supernova, its host galaxy and the type of the host.
- `z`: the heliocentric redshift of the host.
- `t_bmax_mjd`: the date of the maximum in B (modified Julian date).
- `dm15_b`, `e_dm15_b`: the fall of the B magnitude in the 15 days after the maximum, and its uncertainty.
- `s_bv`, `e_s_bv`: the colour stretch of the light curve, and its uncertainty.
- `bmax`, `bv_max`: the B magnitude and the colour B - V at the maximum, fitted here.
- `n_points`: the number of nights from 15 days before to 60 days after the maximum.

`snia-bv.csv`:

- `sn`, `camera`: the supernova and the telescope with its camera.
- `jd`: the Julian date of the night.
- `t_days`: the days from the maximum in B, as observed (not corrected for $1 + z$).
- `b`, `e_b`, `v`, `e_v`: the magnitudes in B and V and their uncertainties.

In the book: `refs/krisciunas2017.yaml`.
