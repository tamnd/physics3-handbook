# Licence of the data

The data are measured and recommended values of the speed of light, typed from published sources. Each value is a fact, given here in a plain table of its own.

- The Comptes rendus of 1849 and 1862 and the Astronomical Papers of 1880 and 1891 are in the public domain.
- The NBS Technical News Bulletin of 1963 is a work of the United States government and is in the public domain.
- Birge's table of 1941 was read in the reprint of Bokulich and Bocchi. The extract takes only its numbers, not the table as printed.
- The extract takes only values and short quotations from Aslakson, DuMond and Cohen, Cohen and others, Cohen and Taylor, and Henrion and Fischhoff.
- The text of Resolution 1 of the 17th CGPM is quoted from the BIPM web site.
- Use the extract freely for teaching and research, and cite the sources as CITATION.md gives.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The files that the numbers were typed from are not in the repository. `fetch.py` keeps the SHA-256 sum of each file as it was read. `python fetch.py --compare` downloads the files again and looks for the typed values in the texts.
