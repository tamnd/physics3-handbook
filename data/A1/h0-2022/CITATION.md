# How to cite the data

Each value of the Hubble constant in `extract/h0.csv` comes from its paper; cite the paper. The column `ref` gives its key in `refs/`.

| year | value (km/s/Mpc) | paper |
|---|---|---|
| 1927 | 625 | G. Lemaître, Annales de la Société Scientifique de Bruxelles 47A, 49-59 (1927); English translation by J.-P. Luminet, General Relativity and Gravitation 45, 1635-1646 (2013), doi:10.1007/s10714-013-1548-3 |
| 1929 | 500 | E. Hubble, Proceedings of the National Academy of Sciences 15, 168-173 (1929), doi:10.1073/pnas.15.3.168 |
| 1931 | 560 | E. Hubble and M. L. Humason, The Astrophysical Journal 74, 43-80 (1931), doi:10.1086/143323 |
| 1958 | 75 | A. Sandage, The Astrophysical Journal 127, 513-526 (1958), doi:10.1086/146483 |
| 1976 | 50.3 ± 4.3 | A. Sandage and G. A. Tammann, The Astrophysical Journal 210, 7-24 (1976), doi:10.1086/154798 |
| 1979 | 100 ± 10 | G. de Vaucouleurs and G. Bollinger, The Astrophysical Journal 233, 433-452 (1979), doi:10.1086/157405 |
| 2001 | 72 ± 8 | W. L. Freedman et al., The Astrophysical Journal 553, 47-72 (2001), doi:10.1086/320638 |
| 2011 | 73.8 ± 2.4 | A. G. Riess et al., The Astrophysical Journal 730, 119 (2011), doi:10.1088/0004-637X/730/2/119 |
| 2013 | 67.3 ± 1.2 | Planck Collaboration, Astronomy & Astrophysics 571, A16 (2014), doi:10.1051/0004-6361/201321591 |
| 2016 | 73.24 ± 1.74 | A. G. Riess et al., The Astrophysical Journal 826, 56 (2016), doi:10.3847/0004-637X/826/1/56 |
| 2018 | 67.4 ± 0.5 | Planck Collaboration, Astronomy & Astrophysics 641, A6 (2020), doi:10.1051/0004-6361/201833910 |
| 2019 | 69.8 ± 1.9 | W. L. Freedman et al., The Astrophysical Journal 882, 34 (2019), doi:10.3847/1538-4357/ab2f73 |
| 2022 | 73.04 ± 1.04 | A. G. Riess et al., The Astrophysical Journal Letters 934, L7 (2022), doi:10.3847/2041-8213/ac5c5b |
| 2023 | 74.6 ± 0.8 | R. B. Tully et al., The Astrophysical Journal 944, 94 (2023), doi:10.3847/1538-4357/ac94d8 |

The years are those of the first release of each result (Planck 2013 and Planck 2018 are named by the year of the release, and Freedman et al. 2001 and Riess et al. 2022 appeared on arXiv a few weeks before the year of the journal).

## How the values were read

`fetch.py` holds each value with the words of the paper that give it (column `quote`) and the page (column `where`). For the papers on arXiv it checks the quoted words in the abstract page. For the older papers it checks the SHA-256 of the scan that was read: the scans of the NASA Astrophysics Data System (<https://articles.adsabs.harvard.edu/>) for 1931, 1958, 1976 and 1979, the scan of PubMed Central for Hubble (1929), and a copy of the translation of 2013 for Lemaître (1927). The uncertainty is the one the paper gives at one standard deviation; `err` is empty where the paper gives none in km/s/Mpc, and the column `note` says what the paper gives instead. For Freedman et al. (2019) the statistical (0.8) and systematic (1.7) uncertainties are added in quadrature. For Tully et al. (2023) only the statistical uncertainty is in `err`; the paper adds a possible systematic error of about 3.

The editorial note of J.-P. Luminet, General Relativity and Gravitation 45, 1619-1633 (2013), doi:10.1007/s10714-013-1547-4 (arXiv:1305.6470), describes how the English translation of 1931 in the Monthly Notices of the Royal Astronomical Society left out the paragraphs of 1927 with the value of the constant.

## Columns

- `year`: the year of the result.
- `h0`, `err`: the Hubble constant and its uncertainty in km/s/Mpc.
- `kind`: `ladder` for distances of galaxies, `cmb` for the cosmic microwave background read with the standard model of cosmology.
- `ref`: the key of the paper in `refs/`.
- `source`: the page or scan that was read.
- `where`, `quote`: the page and the words of the paper.
- `note`: what the paper says of the uncertainty, where `err` needs it.
- `check`: how `fetch.py` checks the source.
