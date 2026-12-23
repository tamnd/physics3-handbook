# Licence of the data

The Review of Particle Physics 2024 is published open access in Physical Review D. Its Crossref record gives the licence CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The record was read on 2026-12-23. PDG serves the Particle Listings as PDFs on https://pdg.lbl.gov and through its API.

- The extract keeps the measured values of the neutron lifetime, their errors, the document ids, the comments and the references. These are facts about measurements, and the extract gives them in a plain form of its own.
- CC BY 4.0 allows reuse with credit in any case. Cite the Review as CITATION.md says.
- The values read in the primary papers on arXiv are facts too; no text or figure of them is kept.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The PDFs that the numbers were typed from are not in the repository. `fetch.py` keeps the SHA-256 sum of each file as it was read. `python fetch.py --compare` reads the PDG API and the arXiv abstracts again and compares their numbers with the table.
