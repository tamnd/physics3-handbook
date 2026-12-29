# Licence of the data

The data come from the series EOP (IERS) 20 C04 of the International Earth Rotation and Reference Systems Service (IERS), a service of the International Astronomical Union (IAU) and the International Union of Geodesy and Geophysics (IUGG). The Earth Orientation Centre of the IERS at Paris Observatory (SYRTE) makes the series. It is the same file as data/M1/iers-lod uses.

- The IERS publishes the series on its public servers (https://hpiers.obspm.fr/iers/eop/eopc04/ and https://datacenter.iers.org/eop.php) for all users. It asks for no fee and no registration.
- On 2026-12-18 (for data/M1/iers-lod) we found no licence text on these servers, in the header of the file, or in the readme of the series (https://hpiers.obspm.fr/eoppc/eop/eopc04/readme). The files and the pages give a contact address: christian.bizouard@obspm.fr for the series, services.iers@obspm.fr for the centre.
- The values are measurements of the rotation of the Earth. The book uses them as facts, cites the source as CITATION.md gives, and keeps a small extract only.
- To confirm: a written statement of the terms of use from the IERS (rule 3 of docs/plan/44-numbers-and-data.md), the same request as for data/M1/iers-lod. Until then the figure can also be made from the full fetch, which reads the file from the IERS server.

The extract in `extract/` is derived from the daily values: the place of the pole and its errors are converted to mas, every fifth day is kept, and the fits and the spectrum are computed. The processing is in `fetch.py`, under the code licence of this repository (LICENSE-CODE).
