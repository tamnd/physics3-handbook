# Licence of the data

The data are the measurements of Michelson's paper of 1880 in the Astronomical Papers of the American Ephemeris and Nautical Almanac. The volume was printed by the United States Government Printing Office for the Navy Department. It is a work of the United States government and is in the public domain. Newcomb's and Michelson's papers in Vol. II of 1891 are works of the same kind.

- The extract holds the printed numbers of the table, the corrections and the groupings, with checks computed from them. Measured values are facts, and the extract gives them in a plain form of its own.
- Use the extract freely for teaching and research, and cite the paper as CITATION.md gives.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The files that the numbers were typed from are not in the repository. `fetch.py` keeps the SHA-256 sum of each file as it was read. `python fetch.py --compare` downloads the Gutenberg text and the R data set `morley` again and compares them with the table.
