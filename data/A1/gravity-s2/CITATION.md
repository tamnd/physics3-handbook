# How to cite the data

S. Gillessen, P. M. Plewa, F. Eisenhauer, R. Sari, I. Waisberg, M. Habibi, O. Pfuhl, E. George, J. Dexter, S. von Fellenberg, T. Ott and R. Genzel, "An Update on Monitoring Stellar Orbits in the Galactic Center", *Astrophysical Journal* 837, 30 (2017), doi:[10.3847/1538-4357/aa5c41](https://doi.org/10.3847/1538-4357/aa5c41), arXiv:[1611.09144](https://arxiv.org/abs/1611.09144). The source is CDS catalogue J/ApJ/837/30, tables table5 (S2 columns only) and table3, read on 23 December 2026 from the VizieR mirror at <https://vizier.cfa.harvard.edu>. M and R0 come from the arXiv source 1611.09144v1 (<https://arxiv.org/src/1611.09144v1>, SHA-256 b0fa83df09dfb6f0923bc6ee9dd2e26fcec2a8401517d74e379d5b7ec820f852), from the equation labelled eq_best_est.

GRAVITY Collaboration (R. Abuter et al.), "Detection of the gravitational redshift in the orbit of the star S2 near the Galactic centre massive black hole", *Astronomy & Astrophysics* 615, L15 (2018), doi:[10.1051/0004-6361/201833718](https://doi.org/10.1051/0004-6361/201833718), arXiv:[1807.09409](https://arxiv.org/abs/1807.09409). The source is Table A.1, read from <https://arxiv.org/src/1807.09409v1> (SHA-256 fcede8b2af8efa458aa2a3747975f7b09051c55feb5096f1c52ca6b76a15df42).

GRAVITY Collaboration (R. Abuter et al.), "Detection of the Schwarzschild precession in the orbit of the star S2 near the Galactic centre massive black hole", *Astronomy & Astrophysics* 636, L5 (2020), doi:[10.1051/0004-6361/202037813](https://doi.org/10.1051/0004-6361/202037813), arXiv:[2004.07187](https://arxiv.org/abs/2004.07187), CC BY 4.0. The source is Table E.1, read from <https://arxiv.org/src/2004.07187v1> (SHA-256 bda7cc9454c57c8d2bfdd93e67d1c6735a516a401a97052baf34c253a765e23e).

This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI: 10.26093/cds/vizier). The original description of the VizieR service was published in A&AS 143, 23.

## `extract/s2-astrometry.csv`

There are 145 positions of S2 relative to Sgr A*, from 1992.224 to 2016.530, a span of 24.3 years, which is 1.5 orbits. 11 are from the NTT (SHARP, 1992 to 2002), 133 from the VLT (NACO) and 1 from Gemini. The columns: `epoch_yr`; `x_mas`, the offset in right ascension, east positive; `y_mas`, the offset in declination; and their errors and the instrument. The positions span the pericentre of 2002.

## `extract/s2-rv.csv`

There are 44 radial velocities of S2, from 2000.487 to 2016.519, a span of 16.0 years. 41 are from the VLT (SINFONI, with NACO before it) and 3 from Keck. They run from +1199 km/s (2000.5, before the pericentre of 2002) to -1571 km/s (2003.3, after it). The errors are 17 to 113 km/s.

## `extract/s-stars.csv`

Table 3 of Gillessen et al. gives the orbital elements of 40 stars: the semi-major axis in arcseconds, the eccentricity, the inclination, the angle of the node, the argument of pericentre, the time of pericentre, the period, the spectral type (e early, l late) and K. The orbit of S111 is hyperbolic (its a is negative and e = 1.09), so it has no period.

## `extract/s2-elements.csv` and `extract/s2-derived.csv`

The elements of S2, and the fitted mass of Sgr A* and its distance R0, from four fits. `gravity2018-kepler` and `gravity2018-precession` are the two columns of Table A.1 of GRAVITY 2018, without and with the Schwarzschild precession. In the fits with precession, the elements are osculating, for the apocentre of 2010.

| Fit | a (mas) | e | P (yr) | pericentre | M (1e6 suns) | R0 (pc) |
|---|---|---|---|---|---|---|
| Gillessen et al. 2017 | 125.5 +- 0.9 | 0.8839 | 16.00 +- 0.02 | 2002.33, so 2018.33 (1 May 2018) | 4.28 +- 0.10 | 8320 +- 70 |
| GRAVITY 2018 | 125.38 +- 0.18 | 0.88473 | 16.0526 | 2018.37965 (19 May 2018) | 4.106 +- 0.034 | 8127 +- 31 |
| GRAVITY 2020 | 125.058 +- 0.044 | 0.884649 | 16.0455 | 2018.37900 (19 May 2018) | 4.261 +- 0.012 | 8246.7 +- 9.3 |

`fetch.py` computes these from each fit: the semi-major axis a R0, the pericentre distance a(1 - e), the Kepler mass (a R0)^3 / P^2, and the speed at pericentre sqrt(GM(1 + e) / (a(1 - e))).

- GRAVITY 2018: a = 1019 AU, pericentre distance 117.5 AU, a Kepler mass of 4.106e6 (equal to the fitted mass), and 7645 km/s at pericentre.
- GRAVITY 2020: 1031 AU, 119.0 AU, 4.261e6, and 7739 km/s.
- Gillessen et al.: 1044 AU, 121 AU and 4.45e6. That is 4 percent above their mass of 4.28e6, which comes from a fit of 17 stars at once, not from the elements of S2 alone.

Times are in Julian years: t = 2000.0 + (JD - 2451545.0) / 365.25. On this scale, t_peri = 2018.37965 is MJD 58257.67, as GRAVITY 2018 prints.

In the book: `refs/gillessen2017.yaml`, `refs/gravity2018.yaml`, `refs/gravity2020.yaml`.
