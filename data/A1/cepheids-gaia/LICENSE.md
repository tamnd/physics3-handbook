# Licence

## The catalogues of Cruz Reyes and Anderson (2023) and Groenewegen (2018)

The names, periods, corrected parallaxes, V magnitudes and colour excesses come from Table 7 of Cruz Reyes and Anderson (2023) and Table 1 of Groenewegen (2018), as the Centre de Données astronomiques de Strasbourg (CDS) gives them in its VizieR catalogues J/A+A/672/A85 and J/A+A/619/A8. The VOTable of a VizieR catalogue names the page of the rules of VizieR as its licence (<https://cds.unistra.fr/vizier-org/licences_vizier.html>). That page could not be opened when the extract was made (it gave 404 on 2026-12-23). Its text of earlier years says: "Retrieved data are free of usage in a scientific context, but the original authors and publication references, including the publisher, must be cited", and "The copyrights of a catalogue depend on the data origin." The two articles are © ESO.

## Gaia DR3

The parallax errors, RUWE, G magnitudes, the epoch photometry of Z Lac and its period come from Gaia DR3. The Gaia license page (<https://www.cosmos.esa.int/web/gaia-users/license>, read on 2026-12-22 for data/A1/jwst-images) says: "Gaia data are distributed under the CC BY-NC 3.0 IGO license. For details and guidelines concerning commercial use of the Gaia data, please see the Terms and Conditions for the use of data in the ESA space science archives." ESA asks for this acknowledgement:

> This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

## The extract

The files in `extract/` keep measured values: periods, parallaxes, magnitudes and colour excesses of 235 Cepheids, and 52 magnitudes of one star. Measured values of this kind are facts. The extract stays under the terms of its sources above (for the Gaia columns CC BY-NC 3.0 IGO), and not under the licence of the book (LICENSE). It is used here, with the full citations, for teaching and for the figures of A1 Chapter 11.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw downloads are not in the repository; `fetch.py` downloads them again and checks the extract against SHA256SUMS.
