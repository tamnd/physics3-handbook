# Licence of the data

The extract is made from the file `DES-SN5YR-1.2.zip` of the DES Supernova 5YR Data Release, version 1.2, by The DES SN Working Group, Zenodo record 12720778, doi:10.5281/zenodo.12720778, https://zenodo.org/records/12720778.

The record gives its licence as "Creative Commons Attribution 4.0 International", with the words: "The Creative Commons Attribution license allows re-distribution and re-use of a licensed work on the condition that the creator is appropriately credited." (read on the record on 28 December 2026). The licence is https://creativecommons.org/licenses/by/4.0/legalcode.

The changes made here: none to the numbers. `extract/hd.csv` is the file `4_DISTANCES_COVMAT/DES-SN5YR_HD.csv` of the zip, byte for byte. `extract/conditions.json` is written by `fetch.py`: the source, the counts of supernovae by survey, and the absolute magnitude for which the release computed its distance moduli, read from `4_DISTANCES_COVMAT/DES-SN5YR_HD+MetaData.csv`. The zip itself (1.5 GB) is not in the repository: `fetch.py` keeps its SHA-256 sum as it was read on 28 December 2026 and downloads it again.

Credit, as the record asks: "When using this data please cite both the data release paper (Sanchez et al. 2024, ApJ, arXiv:2406.05046) and the DES key paper (Dark Energy Survey Collaboration 2024, ApJL, arXiv:2401.02929)". CITATION.md gives both.

The files of `extract/` are under the licence of the book (LICENSE), with the credit above. `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE).
