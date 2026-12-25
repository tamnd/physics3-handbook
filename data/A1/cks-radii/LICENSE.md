# Licence

The numbers come from Table 2 of Fulton and others (2017), as the Centre de Données astronomiques de Strasbourg (CDS) gives them in its VizieR catalogue J/AJ/154/109. The TSV file of the catalogue names the page of the rules of VizieR as its licence (`rights_uri=https://cds.unistra.fr/vizier-org/licences_vizier.html`). That page could not be opened when the extract was made (it gave 404 on 2026-12-24). Its text of earlier years says: "Retrieved data are free of usage in a scientific context, but the original authors and publication references, including the publisher, must be cited", and "The copyrights of a catalogue depend on the data origin." The article is published by the American Astronomical Society through IOP Publishing.

The file in `extract/` holds 8 columns of the 900 rows of the table: periods, radii with their errors and detection statistics. Measured values of this kind are facts. The extract stays under the terms of its source above, and not under the licence of the book (LICENSE). It is used here, with the full citation, for teaching and for a figure of A1 Chapter 13. The same terms apply to `data/A1/51peg-rv`.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw download is not in the repository; `fetch.py` downloads it again and checks the extract against SHA256SUMS.
