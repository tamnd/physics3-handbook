# Licence of the data

The licence attribute of each of the eight netCDF files says: "Data in this file produced by NASA-LaRC are licensed under a Creative Commons Attribution 4.0 International License (https://creativecommons.org/licenses/by/4.0/). Use of the data must be acknowledged following guidelines found at https://ceres.larc.nasa.gov/." Read on 28 December 2026. The credit is the citation in CITATION.md: the CERES EBAF Edition 4.2 data of NASA Langley Research Center, with the papers of Loeb et al. (2018) and Kato et al. (2018).

## Changes made

`fetch.py` averages the monthly maps of the files over the whole Earth, over bands of latitude and over eleven boxes, and writes the means with two decimals. It changes no value of the maps. A figure drawn from the extract cites the papers.

The extract is under CC BY 4.0 with that credit, not under the licence of the book. The repository does not keep the netCDF files: `fetch.py` downloads them into a cache (or reads copies given with `--raw`), checks their SHA-256 and checks the extract against SHA256SUMS. `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE).
