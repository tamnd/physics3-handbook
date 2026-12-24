# Licence

The magnitudes and the parameters of the light curves come from the third data release of the Carnegie Supernova Project (Krisciunas et al. 2017), as the Centre de Données astronomiques de Strasbourg (CDS) gives them in its VizieR catalogue J/AJ/154/211. The answer of VizieR names the page of the rules of VizieR as the licence (<https://cds.unistra.fr/vizier-org/licences_vizier.html>). That page could not be opened when the extract of data/A1/cepheids-gaia was made (404 on 2026-12-23). Its text of earlier years says: "Retrieved data are free of usage in a scientific context, but the original authors and publication references, including the publisher, must be cited", and "The copyrights of a catalogue depend on the data origin." The article of Krisciunas et al. is © the American Astronomical Society.

## The extract

The files in `extract/` keep measured values: redshifts, dates, widths of light curves and magnitudes of 11 supernovae. Measured values of this kind are facts. The extract stays under the terms of its source above, and not under the licence of the book: it may be used with the citation of CITATION.md. It is used here for a figure of A1 Chapter 11.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw downloads are not in the repository; `fetch.py` downloads them again and checks the extract against SHA256SUMS.
