# Licence

The four data sets Eckerle4, Misra1a, Thurber and MGH09 are part of the Statistical Reference Datasets (StRD), which the Information Technology Laboratory of the National Institute of Standards and Technology (NIST), an agency of the government of the United States, publishes on its web site. They are works of the US government and are not subject to copyright in the United States. NIST asks users to cite the data sets as CITATION.md gives.

The observations are readings or generated numbers, and the certified values are computed numbers; facts are not under copyright. The extract in `extract/` is a plain copy of the pairs, of the starting values and of the certified values, digit for digit.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The files of NIST are not in the repository: `fetch.py` keeps their SHA-256 sums as they were read, and `python fetch.py --compare` downloads them again and compares them with the extract.
