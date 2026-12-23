# How to cite the data

The Cepheids and their corrected parallaxes come from M. Cruz Reyes and R. I. Anderson, "A 0.9% calibration of the Galactic Cepheid luminosity scale based on Gaia DR3 data of open clusters and Cepheids", *Astronomy & Astrophysics* 672, A85 (2023), arXiv:[2208.09403](https://arxiv.org/abs/2208.09403), Table 7, through VizieR (J/A+A/672/A85/table7).

The V magnitudes and the colour excesses E(B-V) come from M. A. T. Groenewegen, "The Cepheid period-luminosity-metallicity relation based on Gaia DR2 data", *Astronomy & Astrophysics* 619, A8 (2018), doi:[10.1051/0004-6361/201833478](https://doi.org/10.1051/0004-6361/201833478), arXiv:[1808.05796](https://arxiv.org/abs/1808.05796), Table 1, through VizieR (J/A+A/619/A8/table1). Cruz Reyes and Anderson take their V magnitudes and reddenings from this table.

The parallax errors, RUWE, the Gaia light curve of Z Lac and its period come from Gaia DR3: Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023), doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940), through VizieR (I/355/gaiadr3, I/355/epphot and I/358/vcep). The parallax correction is that of L. Lindegren et al., *Astronomy & Astrophysics* 649, A4 (2021).

The queries are in `fetch.py`; they were run on 2026-12-23.

## `extract/cepheids-pl.csv`

One row per Cepheid (235 rows): the fundamental-mode classical Cepheids of Table 7 that Cruz Reyes and Anderson used in the V band, matched by name to a row of type DCEP in Groenewegen's table. Eleven stars of Table 7 with the V flag did not match and are left out; `fetch.py` prints their names. The columns:

- `name`, `period_d` (the period in days, from Table 7), `gaia_dr3` (the source id).
- `plx_mas`: the Gaia DR3 parallax; `plx_corr_mas`: the parallax with the correction of Lindegren et al. (2021), from Table 7; `e_plx_mas`: the error of the Gaia DR3 parallax. All in mas.
- `ruwe`, `gmag`: from Gaia DR3.
- `vmag`: the mean V magnitude; `ebv`, `e_ebv`: the colour excess E(B-V) and its error, from Groenewegen (2018).

The book fits M_V = a + b (log10 P - 1), with M_V = V - 3.1 E(B-V) + 5 log10(plx_corr / 1 mas) - 10, to the 230 stars with plx_corr / e_plx >= 10, each weighted by 1 / (sigma^2 + 0.1^2), where sigma is the error of M_V from the parallax. `fetch.py` prints: a = -3.963 +- 0.010, b = -2.423 +- 0.039, rms 0.323 mag. This is a simple fit for teaching. Cruz Reyes and Anderson fit the same stars together with Cepheids in clusters, with another law for the dust and a further offset of the parallaxes, and find for V a slope of -2.553 +- 0.071 and a zero point of -4.377 +- 0.033 (their Table 11).

## `extract/zlac-gaia-epochs.csv`

The Gaia DR3 epoch photometry of Z Lac (Gaia DR3 2007201567928631296), 52 transits: `time_g`, `gmag`, `time_bp`, `bpmag`, `time_rp`, `rpmag` (times in days, JD - 2455197.5, the Gaia time; magnitudes in G, BP and RP). The comment line gives the period of Gaia DR3 vari_cepheid, PF = 10.8862175749 +- 0.00156 d, the mean magnitudes and the peak-to-peak amplitude in G, 0.595 mag. Gaia classes the star as a fundamental-mode classical Cepheid (DCEP).
