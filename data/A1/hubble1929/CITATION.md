# How to cite the data

## Hubble (1929)

E. Hubble, "A relation between distance and radial velocity among extra-galactic nebulae", Proceedings of the National Academy of Sciences of the United States of America 15, 168-173 (1929), doi:10.1073/pnas.15.3.168. The scan of the paper is in PubMed Central as PMC522427 (<https://pmc.ncbi.nlm.nih.gov/articles/PMC522427/>). Table 1 is on page 169.

## Slipher (1917)

V. M. Slipher, "Nebulae", Proceedings of the American Philosophical Society 56, 403-409 (1917), bibcode 1917PAPhS..56..403S. Table I is on page 405. The scan was read on the page of J. A. Peacock at the Royal Observatory Edinburgh (<https://www.roe.ac.uk/~jap/slipher/>), which keeps scans of Slipher's papers.

## A transcription

No machine-readable copy of either table was found. The 24 rows of `extract/hubble1929.csv` and the 25 rows of `extract/slipher1917.csv` were typed by hand from the scans and read a second time, row by row. `fetch.py` holds the typed tables, downloads the two scans, checks their SHA-256 and writes the extracts. It also checks that Hubble's rows are in the order of the distance and that his absolute magnitudes have the printed mean, -15.5, and that four of Slipher's nebulae approach.

Things in the print:

- In Hubble's table only the first absolute magnitude, -16.0, carries its minus sign. All of them are absolute magnitudes of galaxies, and the mean is printed -15.5, so all are typed as negative.
- Hubble gives no magnitude of the brightest stars (`m_s`) for the first six objects and for the four in the Virgo cluster; the print has "..", and the extract has an empty field.
- Hubble's notes under the table say that `r` is the "distance in units of 10^6 parsecs", that "the first two are Shapley's values", and that `v` is "measured velocities in km./sec.", of which those of NGC 6822, 221, 224 and 5457 are "recent determinations by Humason".
- Slipher writes the velocities in km per second; "the plus sign denotes the nebula is receding, the minus sign that it is approaching". He gives the mean of the velocities as 570 km/s and says that a value "may be in error by as much as 100 kilometers".

## Columns

`hubble1929.csv`:

- `object`: SMC and LMC for Hubble's "S. Mag." and "L. Mag.", the Small and Large Magellanic Clouds; the others are NGC numbers.
- `m_s`: the photographic magnitude of the brightest stars in the nebula.
- `r_mpc`: the distance in Mpc.
- `v_kms`: the radial velocity in km/s, positive away from us.
- `m_t`, `M_t`: the visual magnitude of the whole nebula (Holetschek's, as corrected by Hopmann, or Hubble's own estimate for the first three) and its absolute visual magnitude.

`slipher1917.csv`:

- `ngc`: the NGC number.
- `v_kms`: the radial velocity in km/s, positive away from us.

In the book: `refs/hubble1929.yaml` and `refs/slipher1917.yaml`.
