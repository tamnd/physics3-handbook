# Licence of the data

NIST serves the Atomic Spectra Database (ASD) as Standard Reference Data. Under the Standard Reference Data Act (15 U.S.C. 290e) NIST can keep a copyright on its databases, and it asks users to cite them. The wavelengths, uncertainties, intensities, level energies and level names that the extract keeps are measured or evaluated values of physical quantities, and facts are not under copyright. The extract keeps 14 lines of five metals, 14 lines of neon, 25 levels of sodium and 5 ionization energies.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw files are not in the repository: `fetch.py` downloads them from NIST and writes the extract again.
