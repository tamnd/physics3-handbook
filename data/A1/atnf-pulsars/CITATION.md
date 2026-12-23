# How to cite the data

R. N. Manchester, G. B. Hobbs, A. Teoh and M. Hobbs, "The Australia Telescope National Facility Pulsar Catalogue", The Astronomical Journal 129, 1993-2006 (2005), doi:10.1086/428488. The catalogue: https://www.atnf.csiro.au/research/pulsar/psrcat, version 2.9.0, read from the archive of releases, https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.v2.9.0.tar.gz (SHA-256 in `fetch.py`). The database in the archive is dated 7 October 2026 and holds 4503 pulsars. Accessed 23 December 2026.

The catalogue asks for both the paper and the web address (LICENSE.md).

`extract/pulsars.csv` has one row for each of the 2979 pulsars of the catalogue with both a period and a period derivative, in the order of the database. The columns are:

- `name`: the name of the pulsar from its position in J2000 coordinates (the parameter PSRJ), as J0534+2200 for the Crab pulsar.
- `p_s`: the period $P$ in seconds, to ten significant figures (the parameter P0, or 1/F0 where the catalogue gives the frequency F0).
- `pdot`: the period derivative $\dot P$, a pure number (seconds for each second), to six significant figures (the parameter P1, or -F1/F0^2 where the catalogue gives the derivative F1 of the frequency).

77 of the rows have $\dot P < 0$, and 4 have $\dot P = 0$. Of the 77, 69 are in globular clusters (the parameter ASSOC of the catalogue), where the acceleration of the pulsar in the cluster changes the period that we see. The figure keeps only the 2898 rows with $\dot P > 0$. The catalogue gives each value at its own epoch (PEPOCH), so the values of one pulsar are not for 2026. For the Crab pulsar the epoch is MJD 48442.5 (1991), and the row gives $P = 33.39241$ ms and $\dot P = 4.20972 \times 10^{-13}$, a characteristic age $P/(2\dot P) = 1257$ years.

In the book: `refs/manchester2005.yaml`.
