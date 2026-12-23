# Licence

The data set Pontius is part of the Statistical Reference Datasets (StRD), which the Information Technology Laboratory of the National Institute of Standards and Technology (NIST), an agency of the government of the United States, publishes on its web site. It is a work of the US government and is not subject to copyright in the United States. NIST asks users to cite the data set as CITATION.md gives.

The 40 pairs are readings, and the certified values are computed numbers; facts are not under copyright. The extract in `extract/` is a plain copy of the pairs and of the certified values, digit for digit.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The file of NIST is not in the repository: `fetch.py` keeps its SHA-256 sum as it was read, and `python fetch.py --compare` downloads it again and compares it with the extract.
