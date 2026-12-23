# Licence of the data

The extract holds the period and the period derivative of 2979 pulsars from the ATNF Pulsar Catalogue, version 2.9.0, of the Australia Telescope National Facility (ATNF), CSIRO. These are measured facts about stars.

The download page of the catalogue (https://www.atnf.csiro.au/research/pulsar/psrcat/download.html, read on 23 December 2026) states its terms in its section "Copyright and Referencing":

- The program PSRCAT is free software under the GNU General Public License, version 3 or later.
- "The programs and databases remain the property of the Australia Telescope National Facility, CSIRO, and are covered by the CSIRO Legal Notice and Disclaimer linked at the bottom of this page."
- "If you make use of information from the ATNF Pulsar Catalogue in a publication, we would appreciate acknowledgement by reference to the publication "The ATNF Pulsar Catalogue", R. N. Manchester, G. B. Hobbs, A. Teoh & M. Hobbs, Astronomical Journal, 129, 1993-2006 (2005) and by quoting the web address https://www.atnf.csiro.au/research/pulsar/psrcat for updated versions."

The CSIRO Legal Notice itself could not be read on 23 December 2026: the web site of CSIRO answered 403 to the script. No fee and no registration are needed to download the catalogue.

The repository does not keep the database or the program. `fetch.py` downloads the release archive into a cache, checks its SHA-256, reads the file psrcat.db in memory and keeps three columns: the name, the period and the period derivative. Where the catalogue gives the frequency and its derivative instead, the script computes the last two from them. The book uses these numbers as facts, with the citation that the catalogue asks for (CITATION.md). The extract `extract/pulsars.csv` is under the licence of the book, with that citation. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
