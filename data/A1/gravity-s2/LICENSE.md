# Licence of the data

## Gillessen et al. 2017 (s2-astrometry.csv, s2-rv.csv, s-stars.csv, and the gillessen2017 rows)

The positions, the radial velocities and the orbital elements are Tables 5 and 3 of S. Gillessen et al., *ApJ* 837, 30 (2017). They are read from VizieR catalogue J/ApJ/837/30 through the mirror at the Harvard-Smithsonian Center for Astrophysics. The General Terms and Conditions of the CDS (<https://cds.unistra.fr/legals/>, read on 23 December 2026) say: "The use of the CDS Web Site is free of charge." They also say: "All Users must comply with the User licence specific to each Dataset." And: "Datasets containing only Public Information are distributed under an Open Licence or ODbL (see: https://www.data.gouv.fr/licences) or CC-BY." What the mirror returns for this catalogue states no licence of its own. The record of the paper at Crossref gives the copyright page of the publisher, <https://iopscience.iop.org/page/copyright>, and no Creative Commons licence. The best mass and distance (M and R0 of gillessen2017) come from the arXiv source of the paper, 1611.09144v1. That source carries the arXiv.org perpetual, non-exclusive license to distribute (<https://arxiv.org/licenses/nonexclusive-distrib/1.0/>), which grants rights to arXiv only.

## GRAVITY Collaboration 2018 (the gravity2018 rows)

These are the elements of Table A.1 of *A&A* 615, L15 (2018), read from the arXiv source 1807.09409v1. The record at Crossref gives the licence page <https://www.edpsciences.org/en/authors/copyright-and-licensing> and no Creative Commons licence. The e-print has the arXiv licence quoted above.

## GRAVITY Collaboration 2020 (the gravity2020 rows)

These are the elements of Table E.1 of *A&A* 636, L5 (2020), read from the arXiv source 2004.07187v1. The record at Crossref gives the licence <https://creativecommons.org/licenses/by/4.0>, Creative Commons Attribution 4.0. Attribution is given in CITATION.md.

## For all

The extract holds only measured and fitted numbers, which are facts of science. The book uses them with a citation to the papers (see CITATION.md). `s2-derived.csv` is computed by `fetch.py` from these numbers. The repository does not keep the VizieR answers or the arXiv sources. `fetch.py` downloads them into a cache and checks the SHA-256 of the three arXiv files. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
