# Licence of the data

The data come from the series EOP (IERS) 20 C04 of the International Earth Rotation and Reference Systems Service (IERS), a service of the International Astronomical Union (IAU) and the International Union of Geodesy and Geophysics (IUGG). The Earth Orientation Centre of the IERS at Paris Observatory (SYRTE) makes the series.

- The IERS publishes the series on its public servers (https://hpiers.obspm.fr/iers/eop/eopc04/ and https://datacenter.iers.org/eop.php) for all users. It asks for no fee and no registration.
- On 2026-12-18 we found no licence text on these servers, in the header of the file, or in the readme of the series (https://hpiers.obspm.fr/eoppc/eop/eopc04/readme). The files and the pages give a contact address: christian.bizouard@obspm.fr for the series, services.iers@obspm.fr for the centre.
- The values are measurements of the rotation of the Earth. The book uses them as facts, cites the source as CITATION.md gives, and keeps a small extract only.
- To confirm: a written statement of the terms of use from the IERS (rule 3 of docs/plan/44-numbers-and-data.md). Until then the lab can also run from the full fetch, which reads the file from the IERS server.

The extract in `extract/` is derived from the daily values: the excess of the length of the day is converted to ms, every fifth day is kept, and the mean of each month is computed. The processing is in `fetch.py`, under the code licence of this repository (LICENSE-CODE).
