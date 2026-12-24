# Licence

## Cosmicflows-4 and HyperLEDA

The distance moduli come from table 2 of Cosmicflows-4 (Tully et al. 2023), and the names of the galaxies from HyperLEDA, as the Centre de Données astronomiques de Strasbourg (CDS) gives them in its VizieR catalogues J/ApJ/944/94 and VII/237. The answer of VizieR names the page of the rules of VizieR as the licence (<https://cds.unistra.fr/vizier-org/licences_vizier.html>). That page could not be opened when the extract of data/A1/cepheids-gaia was made (404 on 2026-12-23). Its text of earlier years says: "Retrieved data are free of usage in a scientific context, but the original authors and publication references, including the publisher, must be cited", and "The copyrights of a catalogue depend on the data origin." The article of Tully et al. is © the American Astronomical Society.

## SDSS

The redshifts and the spectra come from the legacy survey of SDSS (SDSS-I and SDSS-II) in Data Release 18. The credits page of SDSS (<https://classic.sdss.org/collaboration/credits.php>, read on 2026-12-23 for data/A1/sdss-slice) says: "Data from the SDSS public archive may not be used for any commercial publication or other commercial purpose except with explicit approval by the Astrophysical Research Consortium (ARC)." It asks non-commercial publications to carry the acknowledgement that CITATION.md quotes. The book is under a non-commercial licence (LICENSE, CC BY-NC-SA 4.0), and the lab and the figures that use the data carry the acknowledgement.

## The extract

The files in `extract/` keep measured values: positions, redshifts and distance moduli of 11 galaxies, and their spectra between 3800 and 7200 Angstrom. Measured values of this kind are facts. The extract stays under the terms of its sources above, and not under the licence of the book: it may be used for non-commercial purposes, with the citations and the acknowledgement of CITATION.md. It is used here for the lab and the figures of A1 Chapter 11.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw downloads are not in the repository; `fetch.py` downloads them again and checks the extract against SHA256SUMS.
