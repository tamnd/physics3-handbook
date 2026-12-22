# Licence

The astrometry and photometry come from the Gaia Archive of the European Space Agency (ESA), Gaia Data Release 3. The release page of ESA says: "Gaia data are distributed under the CC BY-NC 3.0 IGO license. For details and guidelines concerning commercial use of the Gaia data, please see the Terms and Conditions for the use of data in the ESA space science archives." (<https://www.cosmos.esa.int/web/gaia-users/license>, accessed 2026-12-23.)

The files in `extract/` are a random subset of the rows of Gaia DR3 with a small selection of its columns, and aggregate counts made by the archive. They stay under the Gaia licence, CC BY-NC 3.0 IGO, and not under the licence of the book (LICENSE). The licence asks for attribution and allows no commercial use without the terms of ESA.

ESA asks every user of Gaia DR3 to give this acknowledgement, which we copy as it stands:

> This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

`fetch.py` is under the code licence of this repository (LICENSE-CODE). The raw downloads are not in the repository; `fetch.py` downloads them again and checks the extract against SHA256SUMS.
