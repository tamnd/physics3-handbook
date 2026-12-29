# How to cite the data

The Hubble diagram of the five-year supernova programme of the Dark Energy Survey: the file `4_DISTANCES_COVMAT/DES-SN5YR_HD.csv` of `DES-SN5YR-1.2.zip`, The DES SN Working Group, "DES Supernova 5YR Data Release", version 1.2, Zenodo (2024), doi:10.5281/zenodo.12720778. `fetch.py` read the record on 28 December 2026 (the zip has 1 534 568 826 bytes) and checks its SHA-256. The record asks users to cite both papers:

- B. O. Sánchez, D. Brout, M. Vincenzi, M. Sako, and others, "The Dark Energy Survey Supernova Program: Light Curves and 5 Yr Data Release", The Astrophysical Journal 975, 5 (2024), doi:10.3847/1538-4357/ad739a.
- DES Collaboration, T. M. C. Abbott and others, "The Dark Energy Survey: Cosmology Results with ∼1500 New High-redshift Type Ia Supernovae Using the Full 5 yr Data Set", The Astrophysical Journal Letters 973, L14 (2024), doi:10.3847/2041-8213/ad6f9f.

The 194 supernovae at low redshift come from earlier surveys, which the release names: CfA3 (M. Hicken and others, 2009), CfA4 (M. Hicken and others, 2012), the Carnegie Supernova Project, third release (K. Krisciunas and others, 2017), and the Foundation Supernova Survey.

The files:

- `extract/hd.csv`: 1829 rows, one for each supernova, with the columns `CID` (its name in its survey), `IDSURVEY` (10 DES, 5 CSP, 63 CfA3S, 64 CfA3K, 65 CfA4p2, 66 CfA4p3, 150 Foundation), `zCMB` and `zHEL` (the redshift in the frame of the cosmic microwave background and as seen from the Sun), `zHD` (the redshift of the Hubble diagram: in the frame of the background and corrected for the peculiar velocity of the host), `MU` (the distance modulus) and `MUERR_FINAL` (its uncertainty). The redshifts `zHD` run from 0.025 to 1.121; 197 supernovae have `zHD` below 0.1.
- `extract/conditions.json`: the source, the counts by survey (1635 DES, 118 Foundation, 31 CfA3K, 19 CfA4p2, 15 CfA3S, 8 CSP, 3 CfA4p3) and `M70` = -19.3232.

The distance modulus. The README of the folder `4_DISTANCES_COVMAT` of the zip defines `MU` as the standardised peak magnitude of the supernova minus one absolute magnitude, the same for all, and says that the distances assume a Hubble constant of 70 km/s/Mpc. The release does not print that magnitude. The value `M70` = -19.3232 is our own calculation: `mB_corr - MU` from the file `DES-SN5YR_HD+MetaData.csv` of the zip, which lies between -19.3233 and -19.3232 for all 1829 rows, averaged over the rows. The diagram therefore fixes only the combination $M - 5\log_{10} H_0$ of the absolute magnitude and the Hubble constant: a value of $H_0$ needs an absolute magnitude measured another way, such as the calibration by Cepheids of A. G. Riess and others (2022).

The uncertainty. `MUERR_FINAL` is the statistical uncertainty of each modulus, with the intrinsic scatter of the supernovae, enlarged for the chance that a supernova is not of type Ia. The systematic uncertainties are in a covariance matrix of 1829 by 1829 (`STAT+SYS.txt.gz`, 16 MB) in the same zip. The extract does not keep it, so a fit to `MU` with `MUERR_FINAL` alone gives uncertainties that are too small for cosmology. It keeps instead the diagram compressed with that covariance:

- `extract/nodes.csv` and `extract/nodes-cov.csv`: `fetch.py` adds `MUERR_FINAL` squared to the diagonal of `STAT+SYS.txt.gz`, as the likelihood of the release does. It moves each modulus by $-5\log_{10}[(1 + z_\mathrm{HEL})/(1 + z_\mathrm{HD})]$, and fits the 1829 moduli with a curve that is linear in $\ln z$ between 20 nodes, evenly spaced in $\ln z$ from the smallest `zHD` to the largest. This is the compression of M. Betoule and others, Astronomy & Astrophysics 568, A22 (2014), doi:10.1051/0004-6361/201423413. `nodes.csv` (header `z,mu`) gives the redshift and the fitted modulus of each node, and `nodes-cov.csv` their covariance, 20 rows of 20 numbers without a header. These two files are our own calculation from the release, not files of it. `conditions.json` records the check: flat Lambda-CDM gives the density of matter 0.3526 ± 0.0169 from the full covariance and 0.3528 ± 0.0169 from the nodes.

In the book: `refs/sanchez2024.yaml`, `refs/des2024.yaml` and `refs/betoule2014.yaml`.
