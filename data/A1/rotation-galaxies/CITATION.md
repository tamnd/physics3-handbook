# How to cite the data

F. Lelli, S. S. McGaugh and J. M. Schombert, "SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves", *Astronomical Journal* 152, 157 (2016), doi:[10.3847/0004-6256/152/6/157](https://doi.org/10.3847/0004-6256/152/6/157), arXiv:[1606.09251](https://arxiv.org/abs/1606.09251).

The data come from the SPARC page <https://astroweb.case.edu/SPARC/> (last updated 29 May 2020), read on 23 December 2026:

- MassModels_Lelli2016c.mrt, SHA-256 9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c. These are the Newtonian mass models, Table 2 of the paper, with the same numbers as Rotmod_LTG.zip.
- SPARC_Lelli2016c.mrt, SHA-256 5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243. This is the galaxy sample, Table 1.

The original HI and Halpha rotation curves, as Table 1 of SPARC lists them for these galaxies:

- Be87: K. G. Begeman 1987, PhD thesis, University of Groningen.
- Be91: K. G. Begeman et al. 1991, MNRAS 249, 523.
- CB89: C. Carignan and S. Beaulieu 1989, ApJ 347, 760, doi:10.1086/168167. The file prints "AJ, 347, 192".
- Da06: O. Daigle et al. 2006, MNRAS 367, 469.
- Di08: I. Dicaire et al. 2008, MNRAS 385, 553.
- Fr02: F. Fraternali et al. 2002, AJ 123, 3124, doi:10.1086/340358. The key is used for NGC 2403, but the list of references in the file leaves it out.
- RA85: P. R. Roelfsema and R. J. Allen 1985, A&A 146, 213.
- Sa96: R. H. Sanders 1996, ApJ 473, 117, doi:10.1086/178131. The file prints the volume as 437.

## `extract/rotation-curves.csv`

There are 264 points for seven galaxies. The columns are `galaxy`, `R_kpc`, `V_obs` and `err_V`, then `V_gas`, `V_disk` and `V_bul`, all in km/s, as in SPARC.

- `err_V` is the random error only, from non-circular motions and asymmetries. It leaves out the error of the inclination.
- `V_gas` includes the factor 1.33 for helium, and is negative where the gas pulls outward.
- `V_disk` and `V_bul` are for a mass-to-light ratio of 1 solar unit at 3.6 micrometres. For a ratio Y the speed scales as sqrt(Y).

## `extract/galaxies.csv`

| Galaxy | Type | D (Mpc) | Method | Points | R (kpc) | Vflat (km/s) | Refs |
|---|---|---|---|---|---|---|---|
| NGC 3198 | Sc | 13.80 +- 1.40 | Cepheids | 43 | 0.32 to 44.08 | 150.1 | Da06, Be91, Be87 |
| NGC 2403 | Scd | 3.16 +- 0.16 | tip of the red giant branch | 73 | 0.16 to 20.87 | 131.2 | Da06, Fr02 |
| NGC 6503 | Scd | 6.26 +- 0.31 | tip of the red giant branch | 31 | 0.76 to 23.50 | 116.3 | Be91, Be87 |
| NGC 2841 | Sb | 14.10 +- 1.40 | Cepheids | 50 | 3.44 to 63.64 | 284.8 | Di08, Be91 |
| NGC 7331 | Sb | 14.70 +- 1.50 | Cepheids | 36 | 2.67 to 36.31 | 239.0 | Be91, Be87 |
| UGC 2885 | Sc | 80.60 +- 8.06 | Hubble flow (H0 = 73) | 19 | 1.70 to 74.07 | 289.5 | Sa96, RA85 |
| DDO 154 | Im | 4.04 +- 0.20 | tip of the red giant branch | 12 | 0.49 to 5.92 | 47.0 | Be91, CB89 |

The file also gives the inclination, the luminosity at 3.6 micrometres, the disk scale length, the HI mass and the HI radius, and the quality flag (1 high, 2 medium).

## `extract/baryons-last-point.csv`

This file gives V_bar, the circular speed that the gas and the stars alone would give at the last measured radius. It uses the mass-to-light ratios that Lelli et al. adopt, 0.5 for the disk and 0.7 for the bulge:

V_bar^2 = V_gas|V_gas| + 0.5 V_disk|V_disk| + 0.7 V_bul|V_bul|.

At the last point, V_bar / V_obs is between 0.36 (DDO 154) and 0.57 (NGC 7331). Mass inside a radius goes as V^2, so the gas and the stars there hold an eighth to a third of the mass that the rotation needs.

## Rubin, Ford and Thonnard 1980

Their rotation curves (ApJ 238, 471) are not machine-readable. VizieR has no catalogue J/ApJ/238/471, and the curves exist only as the printed tables and figures of the paper. UGC 2885 is in both that paper and SPARC. In SPARC its curve comes from HI data (Roelfsema and Allen 1985) as compiled by Sanders 1996.

In the book: `refs/lelli2016.yaml`.
