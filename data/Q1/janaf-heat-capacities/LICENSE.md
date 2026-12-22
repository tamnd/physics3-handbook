# Licence of the data

NIST serves the NIST-JANAF Thermochemical Tables (Standard Reference Database 13) as Standard Reference Data. Under the Standard Reference Data Act (15 U.S.C. 290e) NIST can keep a copyright on its databases, and it asks users to cite them. The heat capacities that the extract keeps are measured or evaluated values of physical quantities, and facts are not under copyright. The extract keeps one column of one table (hydrogen, 60 temperatures) and one value from each of 18 other tables.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw files are not in the repository: `fetch.py` downloads them from NIST and writes the extract again.
