# Citation

Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023). doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940).

Gaia Collaboration, T. Prusti, J. H. J. de Bruijne, A. G. A. Brown et al., "The Gaia mission", *Astronomy & Astrophysics* 595, A1 (2016). doi:[10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272).

The members of the clusters: Gaia Collaboration, C. Babusiaux, F. van Leeuwen, M. A. Barstow et al., "Gaia Data Release 2: Observational Hertzsprung-Russell diagrams", *Astronomy & Astrophysics* 616, A10 (2018). doi:[10.1051/0004-6361/201832843](https://doi.org/10.1051/0004-6361/201832843). Tables A1a (the Pleiades and the Hyades) and A1b (NGC 2682, here called M67) through VizieR, doi:[10.26093/cds/vizier.36160010](https://doi.org/10.26093/cds/vizier.36160010).

Gaia Archive of ESA, TAP service <https://gea.esac.esa.int/tap-server/tap>, tables `gaiadr3.gaia_source` and `gaiadr3.dr2_neighbourhood`, queried 2026-12-23.

The book references are `vallenari2023`, `prusti2016` and `babusiaux2018` in `refs/`.

- `extract/members.csv` holds the members of the Pleiades (1326 stars), the Hyades (515) and M67 (1520) in Babusiaux et al. (2018), matched to Gaia DR3 by `gaiadr3.dr2_neighbourhood`. It gives the cluster, the DR3 and DR2 source identifiers, the position (deg, epoch 2016.0), the parallax and its uncertainty (mas), $G$, $G_\mathrm{BP} - G_\mathrm{RP}$ (empty where DR3 has none: 17 stars in the Pleiades, 5 in the Hyades, 3 in M67) and the renormalised unit weight error `ruwe`. Two members have no DR3 parallax.

The distance moduli, ages and reddenings of the three clusters used in the book are those of Table 2 of Babusiaux et al. (2018) and are not in the file.

Written by `fetch.py` for Physics 3.0, volume A1, chapter 8.
