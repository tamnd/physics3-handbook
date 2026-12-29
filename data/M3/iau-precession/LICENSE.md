# Licence of the data

The tables are part of the IERS Conventions (2010), IERS Technical Note No. 36, of the International Earth Rotation and Reference Systems Service (IERS), a service of the International Astronomical Union (IAU) and the International Union of Geodesy and Geophysics (IUGG). The IERS Conventions Centre (BIPM and the US Naval Observatory, with Paris Observatory) keeps them.

- The IERS publishes the Conventions and their tables on public servers (https://iers-conventions.obspm.fr and the mirror ftp://tai.bipm.org/iers/conv2010/) for all users, as the standard models of the IAU and the IERS. It asks for no fee and no registration.
- On 2026-12-29 we found no licence text in the two files or in the listing of the folder of the mirror.
- The values are the coefficients of a model that the IAU adopted. The book uses them as facts, cites the source as CITATION.md gives, and keeps a small extract only: the polynomials, twenty terms, and a series computed from the luni-solar terms. It does not copy the tables; `fetch.py` reads them from the mirror into a cache outside the repository.
- To confirm: a written statement of the terms of use from the IERS (rule 3 of docs/plan/44-numbers-and-data.md), together with the request for data/M3/iers-eop.

The processing is in `fetch.py`, under the code licence of this repository (LICENSE-CODE).
