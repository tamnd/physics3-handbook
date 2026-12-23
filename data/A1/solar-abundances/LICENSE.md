# Licence of the data

The extract holds the numbers of Table 2 of M. Asplund, A. M. Amarsi and N. Grevesse, "The chemical make-up of the Sun: A 2020 vision", Astronomy and Astrophysics 653, A141 (2021), doi:10.1051/0004-6361/202140445.

The paper is open access. Crossref gives the licence https://creativecommons.org/licenses/by/4.0 (Creative Commons Attribution 4.0 International) for the DOI, and EDP Sciences publishes it under that licence. The table may be copied and changed with credit to the authors and the journal. The changes made here: the table, set in two blocks of columns, is turned into one row per element; each plus-minus entry is split into a value column and an error column; and the columns `plotted`, `plotted_err` and `plotted_from` are added (see `CITATION.md`).

`fetch.py` reads the table from the LaTeX source of the e-print arXiv:2105.01661v2. The repository does not keep that source; `fetch.py` downloads it into a cache and checks its SHA-256.

Credit: M. Asplund, A. M. Amarsi and N. Grevesse, A&A 653, A141 (2021), CC BY 4.0. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
