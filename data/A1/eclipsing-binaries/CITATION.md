# Citation

G. Torres, J. Andersen and A. Giménez, "Accurate masses and radii of normal stars: modern results and applications", *The Astronomy and Astrophysics Review* 18, 67-126 (2010). doi:[10.1007/s00159-009-0025-1](https://doi.org/10.1007/s00159-009-0025-1). Preprint: arXiv:[0908.2624](https://arxiv.org/abs/0908.2624).

The catalogue of the CDS: Torres G., Andersen J., Giménez A., "Accurate masses and radii of normal stars", VizieR catalogue J/other/A+ARV/18.67, tables `table1` and `table2`, read through the mirror of the CfA, <https://vizier.cfa.harvard.edu/viz-bin/asu-tsv>, on 2026-12-23. VizieR: doi:[10.26093/cds/vizier](https://doi.org/10.26093/cds/vizier).

The book reference is `torres2010` in `refs/`.

- `extract/stars.csv` holds the 190 stars of the 95 systems of the paper: 94 detached eclipsing binaries and α Centauri. For each star it gives the number and the name of its system, the component (A or B), the spectral type, the mass and the radius in solar units, the effective temperature in kelvin, $\log g$ (cgs), $\log_{10} L/L_\odot$, the uncertainty of each of these except $\log g$, and a flag `pms` that is 1 for the six stars of the three systems that have not yet reached the main sequence (EK Cep, RS Cha and V1174 Ori). Every mass and every radius is known to 3 percent or better. The masses run from 0.214 to 27.27 solar masses.

Written by `fetch.py` for Physics 3.0, volume A1, chapter 8.
