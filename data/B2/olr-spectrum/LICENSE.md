# Licence of the data

The NCEI page of the data set says: "These data were produced by NOAA and are not subject to copyright protection in the United States. NOAA waives any potential copyright and related rights in these data worldwide through the Creative Commons Zero 1.0 Universal Public Domain Dedication (CC0-1.0)."

- The extract `extract/cris-n20-2025-04-15.csv` is one spectrum taken from the granule, apodized and turned into brightness temperatures as CITATION.md describes, and is redistributed on these terms.
- Cite the data as CITATION.md gives.

The two HDF5 files are not in the repository: `fetch.py` downloads them from the open bucket, checks their SHA-256 and writes the extract again. `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE).
