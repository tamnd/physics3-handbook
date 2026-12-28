# Licence of the data

NIST serves the NIST Chemistry WebBook (Standard Reference Database 69) as Standard Reference Data. Under the Standard Reference Data Act (15 U.S.C. 290e) NIST can keep a copyright on its databases, and it asks users to cite them. The constants that the extract keeps are measured values of physical quantities, and facts are not under copyright. The extract keeps 12 constants of one state of one molecule. The levels in `levels.csv` are computed from them by `fetch.py`.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The page of the WebBook is not in the repository: `fetch.py` downloads it from NIST and checks the constants against it.
