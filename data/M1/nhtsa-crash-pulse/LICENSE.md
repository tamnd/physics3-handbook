# Licence of the data

The data come from the Vehicle Crash Test Database of the National Highway Traffic Safety Administration (NHTSA), an agency of the United States Department of Transportation.

- The data are a work of the United States government. Works of US federal employees are not under copyright in the United States (17 U.S.C. § 105).
- The terms of use of nhtsa.gov (https://www.nhtsa.gov/about-nhtsa/terms-use), under "Ownership", say that the information on the site is public information and may be distributed or copied.
- NHTSA asks for no fee and no registration. Cite the source as CITATION.md gives.

The extract in `extract/` is derived from the raw signals: the offset before impact is removed, the CFC 60 filter is applied, and the samples are taken at 1 ms. The processing is in `fetch.py`, under the code licence of this repository (LICENSE-CODE).
