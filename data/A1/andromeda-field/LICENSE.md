# Licence

The numbers come from the Bright Star Catalogue (V/50) and from the catalogue of McConnachie (2012) (J/AJ/144/4), as the Centre de Données astronomiques de Strasbourg (CDS) gives them in VizieR. The VOTable of a VizieR catalogue names the page of the rules of VizieR as its licence (<https://cds.unistra.fr/vizier-org/licences_vizier.html>). That page could not be opened when the extract of data/A1/eclipsing-binaries was made (it gave 404 on 2026-12-23). Its text of earlier years says: "Retrieved data are free of usage in a scientific context, but the original authors and publication references, including the publisher, must be cited", and "The copyrights of a catalogue depend on the data origin."

The file in `extract/` keeps the places and magnitudes of 60 stars and the places of 4 galaxies. Measured values of this kind are facts. The extract stays under the terms of its sources above, and not under the licence of the book (LICENSE). It is used here, with the full citations, for the finder chart of A1 Chapter 11.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw downloads are not in the repository; `fetch.py` downloads them again and checks the extract against SHA256SUMS.
