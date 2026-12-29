# Licence

The files `extract/water-daimon-20C.yml`, `extract/n-bk7-schott.yml` and `extract/silica-malitson.yml` are three files of the refractiveindex.info database of Mikhail Polyanskiy. They are copied byte for byte with one change. The repository allows no en dash or em dash, so `fetch.py` writes the one en dash of `extract/silica-malitson.yml` as " to " ("0.21 to 3.71 μm"). CC0 allows this change. `fetch.py` checks the SHA-256 of each download before the change, and `SHA256SUMS` gives the files as they are in `extract/`. They come from release v2026-05-24, commit aa6abb827d852dac62e30a3add14a4bf1b49c176 of https://github.com/polyanskiy/refractiveindex.info-database.

The database is in the public domain. Its README and its file `database/doc/permission.txt` say so. Mikhail Polyanskiy has waived all copyright and related rights to it. He did this through the CC0 1.0 Universal Public Domain Dedication, https://creativecommons.org/publicdomain/zero/1.0/. The LICENSE file of the repository is the CC0 1.0 legal code. Each of the three files repeats the waiver in its first lines. You may copy, modify and distribute the files, also for commercial use, without asking permission.

CC0 asks for no credit. The book still credits the database and the original measurements, as CITATION.md gives. The three files hold the coefficients of dispersion formulas and the references to their sources. They do not copy text or figures from the papers of Daimon and Masumura or of Malitson, or from the SCHOTT data sheet.

The file `extract/indices.csv` is computed by `fetch.py` from the three files. The CC0 waiver puts no condition on it.

`fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE).

`extract/glasses.csv` is a table that `fetch.py` writes from 26 more files of the same release, `database/data/specs/schott/optical/<glass>.yml`, under the same CC0 waiver. It keeps numbers only: for each glass the values of $n_d$ and $V_d$ and the coefficients of the dispersion formula, as the files give them.

`extract/water-absorption.csv` is a table that `fetch.py` writes from one more file of the same release, `database/data/main/H2O/nk/Segelstein.yml`, under the same CC0 waiver. It keeps numbers only: the wavelength, $n$ and $\kappa$ as the file gives them, and the absorption coefficient computed from them.
