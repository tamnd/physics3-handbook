# How to cite the data

D. Hoffleit and W. H. Warren Jr., The Bright Star Catalogue, 5th revised edition (preliminary version), Yale University Observatory (1991). CDS catalogue V/50, https://cdsarc.cds.unistra.fr/viz-bin/cat/V/50. Read on 23 December 2026 from the copy of HEASARC, https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz, whose SHA-256 `fetch.py` checks.

This research has made use of data of the CDS, Strasbourg, France, and of the HEASARC, a service of the Astrophysics Science Division at NASA/GSFC.

`extract/taurus-stars.csv` holds every star of the catalogue to V magnitude 4.6 with right ascension 50 to 90 degrees and declination +5 to +32 degrees (J2000): Taurus with the Hyades and the Pleiades, and the edges of Orion, Perseus and Auriga. The first line is a comment (#). The columns: `hr` (the number in the catalogue), `catalogue_name` (Flamsteed number and Bayer letter as the catalogue writes them, for example `123Zet Tau`), `name` (a proper name for the four stars the chart labels: Aldebaran, Elnath, Tianguan for Zeta Tauri, and Alcyone for Eta Tauri, the brightest star of the Pleiades; the names follow the IAU Working Group on Star Names), `ra_deg` and `dec_deg` (J2000, degrees, to 0.0001 degree) and `vmag` (V magnitude).

In the book: `refs/hoffleit1991.yaml`.
