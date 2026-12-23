# How to cite the data

W. E. Harris, "A Catalog of Parameters for Globular Clusters in the Milky Way", *Astronomical Journal* 112, 1487 (1996), doi:[10.1086/118116](https://doi.org/10.1086/118116); the 2010 edition of the catalogue, cited as "Harris 1996 (2010 edition)", as the file asks. File <https://physics.mcmaster.ca/~harris/mwgc.dat>, revision of December 2010, 49364 bytes, SHA-256 b457a690adc422fb2e8e05a23e1de50b62d1d5ac10dce99963c956c1b17ca658, read on 23 December 2026 from <https://physics.mcmaster.ca/~harris/Databases.html>.

## `extract/globular-clusters.csv`

157 rows, one per cluster, in the order of the file (by right ascension). Part I and Part II of the file, joined by the ID. The values are as printed in the file; blank means not known. The columns:

- `id`, `name`: the identification and the other usual name (for example NGC 5272 and M 3).
- `ra_j2000`, `dec_j2000`: right ascension (h m s) and declination (d m s), J2000.
- `l_deg`, `b_deg`: Galactic longitude and latitude (deg).
- `r_sun_kpc`: distance from the Sun (kpc).
- `r_gc_kpc`: distance from the Galactic centre (kpc), for R_0 = 8.0 kpc.
- `x_kpc`, `y_kpc`, `z_kpc`: heliocentric Galactic coordinates (kpc). X points toward the Galactic centre, Y in the direction of the Galactic rotation, Z toward the north Galactic pole.
- `fe_h`: the metallicity [Fe/H].
- `ebv`: the foreground reddening E(B-V).
- `v_hb`: the V magnitude of the horizontal branch (or of the RR Lyrae stars).
- `dm_v`: the apparent visual distance modulus (m-M)V, with the extinction in it.
- `mv_t`: the absolute visual magnitude of the whole cluster, M_V,t = V_t - (m-M)V.

Two clusters, as printed:

| id | name | RA, Dec (J2000) | l, b (deg) | R_Sun, R_gc (kpc) | X, Y, Z (kpc) | [Fe/H] | E(B-V) | V_HB | (m-M)V | M_V,t |
|---|---|---|---|---|---|---|---|---|---|---|
| NGC 5272 | M 3 | 13 42 11.62, +28 22 38.2 | 42.22, 78.71 | 10.2, 12.0 | 1.5, 1.3, 10.0 | -1.50 | 0.01 | 15.64 | 15.07 | -8.88 |
| NGC 6205 | M 13 | 16 41 41.24, +36 27 35.5 | 59.01, 40.91 | 7.1, 8.4 | 2.8, 4.6, 4.7 | -1.53 | 0.02 | 14.90 | 14.33 | -8.55 |

## `extract/summary.csv`

- 157 clusters.
- 86 lie within 30 deg of the direction of the Galactic centre, (l, b) = (0, 0), by angular distance (cos d = cos b cos l); 92 lie in the box |l| < 30 deg, |b| < 30 deg; 141 lie in the half of the sky with |l| < 90 deg.
- The mean of X over all 157 clusters is 6.014 kpc; the mean of R_Sun is 15.420 kpc. The catalogue takes R_0 = 8.0 kpc.

In the book: `refs/harris1996.yaml`.
