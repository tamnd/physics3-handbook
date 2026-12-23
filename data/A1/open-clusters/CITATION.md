# How to cite the data

T. Cantat-Gaudin, F. Anders, A. Castro-Ginard, C. Jordi, M. Romero-Gómez, C. Soubiran, L. Casamiquela, Y. Tarricq, A. Moitinho, A. Vallenari, A. Bragaglia, A. Krone-Martins and M. Kounkel, "Painting a portrait of the Galactic disc with its stellar clusters", *Astronomy and Astrophysics* 640, A1 (2020), doi:[10.1051/0004-6361/202038192](https://doi.org/10.1051/0004-6361/202038192), arXiv:[2004.07274](https://arxiv.org/abs/2004.07274). CDS catalogue J/A+A/640/A1, table1. Read on 23 December 2026 from the VizieR mirror at <https://vizier.cfa.harvard.edu>, query `-source=J/A%2BA/640/A1/table1&-out=Cluster,GLON,GLAT,r50,nbstars07,plx,e_plx,Flag,AgeNN,AVNN,DMNN,DistPc&-out.max=unlimited`.

This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI: 10.26093/cds/vizier). The original description of the VizieR service was published in A&AS 143, 23. Source: CDS/VizieR.

## `extract/open-clusters.csv`

1867 rows, one per cluster with all of l, b, r50, plx, AgeNN, AVNN, DMNN and DistPc. The other 150 of the 2017 clusters of the table have AgeNN, AVNN, DMNN and DistPc all blank and are left out. In the order of VizieR (by name). The columns:

- `name`: the cluster (VizieR `Cluster`).
- `l_deg`, `b_deg`: the mean Galactic longitude and latitude of the members (deg).
- `r50_deg`: the radius that holds half of the members (deg).
- `n_members`: the number of members with a probability above 0.7.
- `plx_mas`, `sd_plx_mas`: the mean and the standard deviation of the Gaia DR2 parallaxes of the members (mas). The standard deviation is the spread of the members, not the error of the mean.
- `log_age_yr`: log10 of the age in years (`AgeNN`).
- `av_mag`: the extinction A_V (`AVNN`).
- `dm_mag`: the distance modulus (`DMNN`), corrected for the extinction.
- `dist_pc`: the distance in pc that VizieR gives (`DistPc`, "converted distance modulus", that is 10^(DMNN / 5 + 1), to within 1.4 percent from the rounding of DMNN). It is not 1 / parallax.
- `inv_plx_pc`: 1000 / plx_mas, rounded to 1 pc, with no correction for the zero point of the Gaia DR2 parallaxes.
- `d_noext_pc`: 10^((DMNN + AVNN) / 5 + 1), rounded to 1 pc: the distance that the apparent distance modulus gives when the extinction is left out, as before Trumpler (1930).

The ages, extinctions and distance moduli come from a neural network applied to the Gaia DR2 photometry and parallaxes of the members.

## `extract/summary.csv`

- 2017 rows in the table, 1867 complete.
- 990 complete rows with `dist_pc` < 3000 and |b| < 5 deg. Their median of A_V / (dist_pc / 1000) is 0.679 mag per kpc, and their median of d_noext_pc / dist_pc is 1.755.

In the book: `refs/cantatgaudin2020.yaml`.
