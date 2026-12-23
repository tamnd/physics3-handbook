# How to cite the data

The redshifts come from the legacy survey of the Sloan Digital Sky Survey (SDSS-I and SDSS-II), as Data Release 18 serves them in SkyServer (<https://skyserver.sdss.org/dr18/>). The survey is described by D. G. York et al., "The Sloan Digital Sky Survey: Technical Summary", The Astronomical Journal 120, 1579-1587 (2000), doi:10.1086/301513, and the release by A. Almeida et al., "The Eighteenth Data Release of the Sloan Digital Sky Surveys: Targeting and First Spectra from SDSS-V", The Astrophysical Journal Supplement Series 267, 44 (2023), doi:10.3847/1538-4365/acda98.

The SQL query is in `fetch.py`; it was run on 2026-12-23 and gave 21 334 galaxies. `extract/sdss-slice.csv` has one row per galaxy, sorted by right ascension:

- `ra`: right ascension in degrees (3 decimals), from 120 to 250.
- `z`: the redshift (4 decimals), from 0.005 to 0.15.

All the galaxies lie within 1.25 degrees of the celestial equator, so the plot of `z` against `ra` is nearly a flat slice of space. The declination is not kept.

SDSS asks that non-commercial publications that use its data include this acknowledgement (<https://classic.sdss.org/collaboration/credits.php>, read on 2026-12-23):

> Funding for the SDSS and SDSS-II has been provided by the Alfred P. Sloan Foundation, the Participating Institutions, the National Science Foundation, the U.S. Department of Energy, the National Aeronautics and Space Administration, the Japanese Monbukagakusho, the Max Planck Society, and the Higher Education Funding Council for England. The SDSS Web Site is http://www.sdss.org/.

In the book: `refs/york2000.yaml` and `refs/almeida2023.yaml`.
