# Citation

Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023). doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940).

Gaia Collaboration, T. Prusti, J. H. J. de Bruijne, A. G. A. Brown et al., "The Gaia mission", *Astronomy & Astrophysics* 595, A1 (2016). doi:[10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272).

The photometry: M. Riello, F. De Angeli, D. W. Evans et al., "Gaia Early Data Release 3: Photometric content and validation", *Astronomy & Astrophysics* 649, A3 (2021). doi:[10.1051/0004-6361/202039587](https://doi.org/10.1051/0004-6361/202039587).

Gaia Archive of ESA, TAP service <https://gea.esac.esa.int/tap-server/tap>, table `gaiadr3.gaia_source`, queried 2026-12-22.

The book references are `vallenari2023`, `prusti2016` and `riello2021` in `refs/`.

## The sample and the cut

The stars within 100 pc are the sources of Gaia DR3 with a parallax above 10 mas. There are 574 531 of them; 497 995 of them have a $G_\mathrm{BP} - G_\mathrm{RP}$ colour, and 372 226 have a parallax at least 10 times its standard error (`parallax_over_error > 10`). Many of the sources with a large relative error are not near stars at all, but faint distant sources whose parallax is spoiled by a close neighbour; a cut on the relative error removes most of them.

The whole sample, at the precision of the extract, would take about 55 MB. The extracts must stay under 2 MB (docs/content-format.md, section 7), so the data set keeps:

- a random subset of the whole sample, with no cut but the parallax, so that the reader can make the cuts. Gaia gives each source of DR3 a `random_index`, a random permutation of 0 to 1 811 709 770. The sources with `random_index < 40000000` are a random 2.21 percent of the catalogue: 12 665 of the stars within 100 pc. The query is exact, so a new run gives the same rows;
- the counts of the clean part of the full sample on a grid of colour and absolute magnitude, made by the archive. Of the 348 603 sources with `parallax_over_error > 10` and a colour, 227 629 pass the filters of the Hertzsprung-Russell diagrams of Gaia DR2 (below);
- the number of sources of the full sample in bins of the relative parallax error.

The filters of the grid are those of Gaia Collaboration, C. Babusiaux, F. van Leeuwen et al., "Gaia Data Release 2: Observational Hertzsprung-Russell diagrams", *Astronomy & Astrophysics* 616, A10 (2018), doi:[10.1051/0004-6361/201832843](https://doi.org/10.1051/0004-6361/201832843), section 2.1 and appendix B: `parallax_over_error > 10`; `phot_g_mean_flux_over_error > 50` and `phot_bp_mean_flux_over_error` and `phot_rp_mean_flux_over_error` above 20; `phot_bp_rp_excess_factor` between $1.0 + 0.015\,(G_\mathrm{BP} - G_\mathrm{RP})^2$ and $1.3 + 0.06\,(G_\mathrm{BP} - G_\mathrm{RP})^2$; `visibility_periods_used > 8`; and their cut on the chi-square of the astrometric fit. They were made for DR2 and are used here unchanged on DR3. Without them a smear of faint sources, whose BP and RP fluxes take in the light of a neighbour or a wrong background, fills the space between the white dwarfs and the main sequence. The book reference is `babusiaux2018` in `refs/`.

The exact queries are in the docstring of `fetch.py`.

## The files

- `extract/sample-100pc.csv` holds the 12 665 sources of the random subset, sorted by `source_id`: the position (deg, ICRS, epoch 2016.0), `parallax` and `parallax_error` (mas), `phot_g_mean_mag`, `phot_bp_mean_mag`, `phot_rp_mean_mag` and `bp_rp` (mag), and `ruwe`, the renormalised unit weight error of the astrometric fit (near 1 for a good fit of a single star). A field is empty where DR3 has no value: 1654 sources have no colour and 27 have no $G$. Of the 12 665, 8270 have `parallax_over_error > 10`, and 7765 of these have a colour.
- `extract/hess-100pc.csv` holds the counts of the 227 629 sources that pass the filters, in cells 0.025 mag wide in $G_\mathrm{BP} - G_\mathrm{RP}$ and 0.05 mag high in $M_G = G + 5 \log_{10}(\varpi/\mathrm{mas}) - 10$: the lower edges of the cell and the count, for the 11 678 cells that hold a source. There is no correction for dust, which dims the stars within 100 pc by a few hundredths of a magnitude, and none for the zero point of the parallax, about 0.02 mas (0.2 percent of a parallax of 10 mas).
- `extract/counts-100pc.csv` holds the number of sources with parallax > 10 mas in bins of $\log_{10}$ of `parallax_over_error` 0.5 wide, all of them and those with a colour.

Written by `fetch.py` for Physics 3.0, volume A1, chapter 8.
