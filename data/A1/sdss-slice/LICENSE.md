# Licence

The credits page of SDSS (<https://classic.sdss.org/collaboration/credits.php>, read on 2026-12-23) says: "Data from the SDSS public archive may not be used for any commercial publication or other commercial purpose except with explicit approval by the Astrophysical Research Consortium (ARC)." It asks non-commercial publications to carry the acknowledgement that CITATION.md quotes. The book is under a non-commercial licence (LICENSE, CC BY-NC-SA 4.0), and the figure that uses the data carries the acknowledgement in its source.

The file in `extract/` keeps two measured values, the right ascension and the redshift, of 21 334 galaxies. Measured values of this kind are facts. The extract stays under the terms of SDSS above, and not under the licence of the book: it may be used for non-commercial purposes, with the citation and the acknowledgement of CITATION.md.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw download is not in the repository; `fetch.py` downloads it again and checks the extract against SHA256SUMS.
