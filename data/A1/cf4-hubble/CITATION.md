# How to cite the data

## The distances

R. B. Tully, C. Kourkchi, H. M. Courtois et al., "Cosmicflows-4", The Astrophysical Journal 944, 94 (2023), doi:10.3847/1538-4357/ac94d8. The tables are in VizieR as J/ApJ/944/94 (doi:10.26093/cds/vizier.19440094), read from the mirror at <https://vizier.cfa.harvard.edu/>. Table 2 gives the distance modulus of each galaxy from all its methods (DM) and from each method on its own; table "groups" gives the distance modulus of each group of galaxies (DMzp). The supernova scale of Cosmicflows-4 is tied to its own zero point, from Cepheids and the tip of the red giant branch, so the Hubble constant that these distances give depends on that zero point.

The PGC numbers of the galaxies that are not in table 2 come from HyperLEDA, VizieR catalogue VII/237 (G. Paturel et al., "HYPERLEDA. I. Identification and designation of galaxies", Astronomy and Astrophysics 412, 45-55 (2003)).

The 24 objects are those of Table 1 of E. Hubble, "A relation between distance and radial velocity among extra-galactic nebulae", Proceedings of the National Academy of Sciences 15, 168-173 (1929), doi:10.1073/pnas.15.3.168 (data set data/A1/hubble1929).

## The choice of galaxies

`fetch.py` runs the queries on 2026-12-23.

- `cf4-snia.csv`: every galaxy of table 2 with a supernova distance (DMsnIa > 0) and a distance of at most 400 Mpc, on the whole sky. This gave 988 galaxies, from 4.2 to 398.7 Mpc.
- `cf4-methods.csv`: for each of the eight methods of table 2, the distances of all 55 877 galaxies of the table that have a modulus from it.
- `hubble1929-cf4.csv`: for each object of Hubble's table, the galaxy of table 2 nearest to the position of its name, within 5 arcmin (5 degrees for the Magellanic Clouds). For a galaxy that is not in table 2, the distance of its group.

## Columns

`cf4-snia.csv`:

- `pgc`: the PGC number.
- `vcmb`: the velocity in the frame of the cosmic microwave background in Cosmicflows-4, in km/s.
- `dm_snia`, `e_dm_snia`: the supernova distance modulus and its uncertainty in magnitudes.
- `d_mpc`, `e_d_mpc`: the distance $d = 10^{\mathrm{DM}/5 - 5}$ Mpc and its uncertainty $d \ln 10 \, e/5$.

`cf4-methods.csv`:

- `method`: the method, named as in `methods` below.
- `n`: the number of galaxies of table 2 with a distance modulus from the method.
- `d_min`, `d_p05`, `d_med`, `d_p95`, `d_max`: the least distance, the 5th percentile, the median, the 95th percentile and the largest distance of those galaxies, in Mpc.

`hubble1929-cf4.csv`:

- `object`: the name as in data/A1/hubble1929.
- `pgc`: the PGC number of the galaxy of Cosmicflows-4 (or of the main galaxy of its group).
- `sep`: the distance in the sky between the position of the name and the galaxy, in arcmin (in degrees for the SMC and the LMC).
- `dm`, `e_dm`: the distance modulus and its uncertainty in magnitudes (DM of table 2, or DMzp of the group).
- `d_mpc`, `e_d_mpc`: the distance and its uncertainty in Mpc, as above.
- `methods`: the methods of table 2 that have a value (ceph: Cepheids; trgb: tip of the red giant branch; sbf: surface brightness fluctuations; snIa, snII: supernovae; tf: Tully-Fisher; fp: fundamental plane; mas: the maser of NGC 4258), or "group of N" for a group of N galaxies ("group" where the table gives N = 0).
- `ra_deg`, `dec_deg`: the J2000 position of the object in degrees, as the name resolver Sesame of the CDS (<https://cds.unistra.fr/cgi-bin/Sesame>) gives it for the name, through VizieR, which writes it in the header of its answer. Sesame looks the name up in SIMBAD, NED and VizieR. For the Magellanic Clouds it is the centre of the cloud.

In the book: `refs/tully2023.yaml`, `refs/paturel2003.yaml` and `refs/hubble1929.yaml`.
