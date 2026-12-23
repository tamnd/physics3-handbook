# How to cite the data

The abundances of 83 elements in the Sun, from Table 2 of

- M. Asplund, A. M. Amarsi and N. Grevesse, "The chemical make-up of the Sun: A 2020 vision", Astronomy and Astrophysics 653, A141 (2021), doi:10.1051/0004-6361/202140445, arXiv:2105.01661.

`fetch.py` read the table on 23 December 2026 from the LaTeX source of arXiv:2105.01661v2 (the last version), whose SHA-256 it checks. The DOI was checked on Crossref.

Table 2 is "Present-day solar photospheric abundances together with those in CI chondrites (Palme et al. 2014), renormalised to the solar Si abundance". The CI values come from H. Palme, K. Lodders and A. Jones, "Solar System Abundances of the Elements", in Treatise on Geochemistry, 2nd edition, volume 2, pages 15 to 36 (Elsevier, 2014), renormalised by Asplund et al. These are the present-day photospheric values; the proto-solar values of the paper, which add corrections for the settling of elements in the Sun, are not in the extract.

The abundance of element X is log eps(X) = log10(N_X / N_H) + 12, where N is the number of atoms per unit volume, so hydrogen has 12.00 by definition.

`extract/solar-abundances.csv` has one row per element, Z = 1 to 92 without Tc, Pm, Po, At, Rn, Fr, Ra, Ac and Pa, which have no value in the table. The first line is a comment (#). The columns:

- `z`, `element`: atomic number and symbol.
- `photosphere`, `photosphere_err`: the present-day photospheric value and its error, as printed; empty where the table gives none (15 elements). For He the value comes from helioseismology, for Ne and Ar from the solar wind, for Xe from nuclear physics (see `comment`); Kr has the comment "solar wind" too. The others come from spectra of the photosphere.
- `ci_chondrites`, `ci_chondrites_err`: the CI-chondrite value renormalised to the solar Si abundance. It is low for H, He, C, N, O and the noble gases, which the meteorites did not keep.
- `comment`: the comment column of the table.
- `plotted`, `plotted_err`, `plotted_from`: the photospheric value where there is one, otherwise the CI value. This follows Fig. 1 of the paper, except that the paper corrects the CI values for a small trend with condensation temperature, and the extract does not.

In the book: `refs/asplund2021.yaml`.
