# How to cite the data

The stars come from the Bright Star Catalogue, 5th revised edition: D. Hoffleit and W. H. Warren Jr., *The Bright Star Catalogue*, 5th revised edition, Yale University Observatory (1991), catalogue V/50 of the CDS, through VizieR. In the book: `refs/hoffleit1991.yaml`.

The places of the four galaxies come from A. W. McConnachie, "The observed properties of dwarf galaxies in and around the Local Group", *The Astronomical Journal* 144, 4 (2012), doi:10.1088/0004-6256/144/1/4, through VizieR (J/AJ/144/4/catalog). In the book: `refs/mcconnachie2012.yaml`.

The queries are in `fetch.py`; they were run on 2026-12-23. `extract/andromeda-field.csv` has 64 rows, with the columns:

- `kind`: `star` or `galaxy`.
- `hr`: the number of the star in the Bright Star Catalogue (empty for a galaxy).
- `name`: the name of the star in the catalogue, the Flamsteed number and the Bayer letter with the constellation, as `21Alp And`; or the name of the galaxy (M31, M32, NGC 205, M33).
- `ra_deg`, `dec_deg`: the J2000 right ascension and declination in degrees, computed by VizieR from the catalogue.
- `vmag`: the V magnitude of the star (empty for a galaxy).

The 60 stars are all the stars of the catalogue with V < 4.6 within 28 degrees of the centre of M31. The circle reaches Cassiopeia in the north, Pegasus in the south-west and Perseus in the east.
