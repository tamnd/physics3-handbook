# Licence of the data

The spectrum comes from the Legacy Archive for Microwave Background Data Analysis (LAMBDA) of NASA. LAMBDA is part of NASA, an agency of the government of the United States, and puts no limits on the use of its data products. It asks users to cite the paper of the data, which CITATION.md gives. The values of the spectrum are measurements, and facts are not under copyright. The extract keeps all 43 rows and all 5 columns of the file, with the radiance written out in MJy/sr.

The CSV file of `extract/` is under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw file is not in the repository: `fetch.py` downloads it from LAMBDA and writes the extract again.
