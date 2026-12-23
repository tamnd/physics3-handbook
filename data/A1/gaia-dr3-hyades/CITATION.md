# Citation

Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023). doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940).

Gaia Collaboration, T. Prusti, J. H. J. de Bruijne, A. G. A. Brown et al., "The Gaia mission", *Astronomy & Astrophysics* 595, A1 (2016). doi:[10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272).

The members of the Hyades: Gaia Collaboration, C. Babusiaux, F. van Leeuwen, M. A. Barstow et al., "Gaia Data Release 2: Observational Hertzsprung-Russell diagrams", *Astronomy & Astrophysics* 616, A10 (2018). doi:[10.1051/0004-6361/201832843](https://doi.org/10.1051/0004-6361/201832843). Table A1a through VizieR, doi:[10.26093/cds/vizier.36160010](https://doi.org/10.26093/cds/vizier.36160010).

The parallax zero point: L. Lindegren, U. Bastian, M. Biermann et al., "Gaia Early Data Release 3: Parallax bias versus magnitude, colour, and position", *Astronomy & Astrophysics* 649, A4 (2021). doi:[10.1051/0004-6361/202039653](https://doi.org/10.1051/0004-6361/202039653).

Gaia Archive of ESA, TAP service <https://gea.esac.esa.int/tap-server/tap>, tables `gaiadr3.gaia_source` and `gaiadr3.dr2_neighbourhood`, queried 2026-12-22.

The book references are `vallenari2023`, `prusti2016`, `babusiaux2018` and `lindegren2021b` in `refs/`.

- `extract/hyades.csv` holds the 515 members of the Hyades in Table A1a of Babusiaux et al. (2018), matched to Gaia DR3 by `gaiadr3.dr2_neighbourhood`. It gives the DR3 and DR2 source identifiers, the position (deg), the parallax and the proper motion with their uncertainties (mas and mas/yr), $G$, $G_\mathrm{BP} - G_\mathrm{RP}$, the radial velocity (km/s) where DR3 has one, the number of astrometric parameters solved (31 for five, 95 for six, 3 for two), and the zero point `zpt` (mas) of Lindegren et al. (2021) where it applies. One member has only two parameters and no parallax.
- `extract/nearby-stars.csv` holds Barnard's star and the two stars of 61 Cygni, with the same columns.
- `extract/barnard-field.csv` holds the sources with $G < 18$ in a box 6 arcmin square around Barnard's star at the epoch 2016.0, with the position, the parallax, the proper motion and $G$, for the figure of its motion.
- `extract/parallax-error-by-g.csv` holds the median parallax uncertainty of Gaia DR3 in bins of $G$ 0.5 mag wide, computed from counts on a random subset of the catalogue: the edges of the bin, the number of sources, the median `parallax_error` (mas) and the limit on `random_index` that set the subset. Bins with fewer than 20 sources are left out.

Written by `fetch.py` for Physics 3.0, volume A1, chapter 6.
