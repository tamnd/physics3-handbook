# Licence of the data

The Zenodo record doi:10.5281/zenodo.7388032 states the licence "Creative Commons Attribution 4.0 International" (CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>), read on 2026-12-24. The credit is the citation in CITATION.md.

## Changes made

`fetch.py` takes one of the files of the zip, the spectrum of the FIREFLy reduction, and writes its three arrays as text at 7 significant digits. Nothing else is changed. A figure drawn from it cites the paper and the record.

The extract is under CC BY 4.0 with that credit, not under the licence of the book. The repository does not keep the zip: `fetch.py` downloads it into a cache (or reads a copy given with `--raw`), checks the SHA-256 of the zip and of the member, and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
