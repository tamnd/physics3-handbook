# Licence of the data

R. L. Kurucz serves the atlas on his public web site at the Harvard-Smithsonian Center for Astrophysics (http://kurucz.harvard.edu/sun/fluxatlas2005/). The site and its read-me files, read on 22 December 2026, give no licence and no terms of use, and the paper asks for no more than a citation. The residual fluxes are measurements of the light of the Sun, and facts are not under copyright. The extract keeps 380 nm to 700 nm of the 300 nm to 1000 nm of the atlas, averaged to a step of 0.01 nm, and two windows of 1.2 nm at the full step. Cite the data as CITATION.md gives.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw file (25 MB) is not in the repository: `fetch.py` downloads it from the site, checks its SHA-256 and writes the extract again.
