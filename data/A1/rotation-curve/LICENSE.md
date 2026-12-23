# Licence of the data

## Eilers et al. 2019 (eilers2019-vc.csv)

The 38 rows are Table 1 of A.-C. Eilers, D. W. Hogg, H.-W. Rix and M. K. Ness, *ApJ* 871, 120 (2019). `fetch.py` reads them from the LaTeX source of the arXiv e-print 1810.09466v2. The paper is published by the American Astronomical Society through IOP Publishing; its record at Crossref gives the licence page <https://iopscience.iop.org/page/copyright>, the usual copyright of the publisher, not a Creative Commons licence. The e-print carries the arXiv.org perpetual, non-exclusive license to distribute (<https://arxiv.org/licenses/nonexclusive-distrib/1.0/>), which grants rights to arXiv only. The table is not on VizieR. No source states an open licence for it.

## McClure-Griffiths and Dickey 2016 (hi-terminal-velocities.csv)

The 748 rows are VizieR catalogue J/ApJ/831/124, table1, read through the VizieR mirror at the Harvard-Smithsonian Center for Astrophysics. The General Terms and Conditions of the CDS (<https://cds.unistra.fr/legals/>, read on 23 December 2026) say: "The use of the CDS Web Site is free of charge." They say: "All Users must comply with the User licence specific to each Dataset." And: "Datasets containing only Public Information are distributed under an Open Licence or ODbL (see: https://www.data.gouv.fr/licences) or CC-BY." The catalogue states no licence of its own in what the mirror gives, and its ReadMe at CDS could not be read (the CDS site answered "Page unavailable" on 22 and 23 December 2026). The paper (*ApJ* 831, 124) has the same IOP copyright page at Crossref, and its e-print (arXiv:1608.03683v1, read only to check the assumptions) the same arXiv licence.

## For both

No licence lets anyone reuse these papers beyond the facts of science they report. The book uses only those facts, the measured velocities and the assumed constants, with a citation to the papers (see CITATION.md). `assumptions.csv` quotes short pieces of the LaTeX sources, only to show where each number is. The repository does not keep the arXiv sources or the VizieR answer; `fetch.py` downloads them into a cache and checks the SHA-256 of the two arXiv files. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
