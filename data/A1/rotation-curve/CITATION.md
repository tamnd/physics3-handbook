# How to cite the data

A.-C. Eilers, D. W. Hogg, H.-W. Rix and M. K. Ness, "The Circular Velocity Curve of the Milky Way from 5 to 25 kpc", *Astrophysical Journal* 871, 120 (2019), doi:[10.3847/1538-4357/aaf648](https://doi.org/10.3847/1538-4357/aaf648), arXiv:[1810.09466](https://arxiv.org/abs/1810.09466). Table 1, read from the LaTeX source of 1810.09466v2 (<https://arxiv.org/src/1810.09466v2>, SHA-256 91e22a3c7fe25f89ea18d995a90b76fdac925407d1d62a6d752df80e9c00f7ca) on 23 December 2026.

N. M. McClure-Griffiths and J. M. Dickey, "Milky Way Kinematics. II. A Uniform Inner Galaxy H I Terminal Velocity Curve", *Astrophysical Journal* 831, 124 (2016), doi:[10.3847/0004-637X/831/2/124](https://doi.org/10.3847/0004-637X/831/2/124), arXiv:[1608.03683](https://arxiv.org/abs/1608.03683). CDS catalogue J/ApJ/831/124, table1, read on 23 December 2026 from the VizieR mirror at <https://vizier.cfa.harvard.edu>, query `-source=J/ApJ/831/124/table1&-out=GLON,vLSR,vMOD&-out.max=unlimited`.

This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI: 10.26093/cds/vizier). The original description of the VizieR service was published in A&AS 143, 23. Source: CDS/VizieR.

## `extract/eilers2019-vc.csv`

38 rows, R = 5.27 to 24.82 kpc, about every 0.5 kpc. The columns: `R_kpc` (Galactocentric radius), `vc_kms` (circular velocity), `sigma_minus_kms` and `sigma_plus_kms` (the lower and the upper error bar), as printed. The errors are the formal ones, from bootstrapping; the paper puts the systematic errors at 2 to 5 percent out to R of about 20 kpc. The LaTeX source holds nine more rows below R = 5 kpc, commented out (the paper leaves out the inner 5 kpc because of the bar); they are not used.

## `extract/hi-terminal-velocities.csv`

748 rows, l = 18.412 to 66.968 deg, the first quadrant. The columns: `l_deg` (Galactic longitude), `vt_kms` (the measured HI terminal velocity, VizieR `vLSR`, LSR) and `vt_model_kms` (the terminal velocity predicted by their fitted rotation curve, VizieR `vMOD`). The data come from the VLA Galactic Plane Survey: 1 arcmin resolution and 0.83 km/s channels. The terminal velocity at longitude l gives the circular velocity at R = R_0 sin l by Theta(R) = |V_t| + Theta_0 |sin l|, for R_0 = 8.5 kpc and Theta_0 = 220 km/s. The fourth quadrant (McClure-Griffiths and Dickey 2007, ApJ 671, 427) is not on VizieR and is not here.

## `extract/assumptions.csv`

The constants each paper assumes and its main result, each with the piece of the LaTeX source that gives it (`fetch.py` checks that each piece is in the source):

| Paper | Quantity | Value |
|---|---|---|
| Eilers et al. 2019 | R_sun | 8.122 +- 0.031 kpc (from GRAVITY 2018) |
| Eilers et al. 2019 | z_sun | 0.025 kpc |
| Eilers et al. 2019 | velocity of the Sun relative to the Galactic centre (v_x, v_y, v_z) | (-11.1, 245.8, 7.8) km/s |
| Eilers et al. 2019 | v_c(R_sun), result | 229.0 +- 0.2 km/s |
| Eilers et al. 2019 | dv_c/dR, result | -1.7 +- 0.1 km/s/kpc |
| McClure-Griffiths and Dickey 2016 | R_0 | 8.5 kpc (IAU) |
| McClure-Griffiths and Dickey 2016 | Theta_0 | 220 km/s (IAU) |
| McClure-Griffiths and Dickey 2016 | joint fit of both quadrants | Theta(R)/Theta_0 = 0.171 (R/R_0) + 0.889 |
| McClure-Griffiths and Dickey 2016 | HI data | 1 arcmin, 0.83 km/s channels |

Eilers et al. need no local standard of rest; their v_y = 245.8 km/s is the full motion of the Sun around the centre. McClure-Griffiths and Dickey work in the LSR with Theta_0 = 220 km/s. So their curves differ in scale: to compare them, the terminal velocities must be turned into Theta(R) with one choice of R_0 and Theta_0.

In the book: `refs/eilers2019.yaml`, `refs/mccluregriffiths2016.yaml`.
