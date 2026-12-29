# How to cite the data

The database: M. N. Polyanskiy, Refractiveindex.info database of optical constants, Scientific Data 11, 94 (2024), DOI 10.1038/s41597-023-02898-2. Files of release v2026-05-24, commit aa6abb827d852dac62e30a3add14a4bf1b49c176 of https://github.com/polyanskiy/refractiveindex.info-database. Read on 23 December 2026.

The sources of the files:

- Water: M. Daimon and A. Masumura, Measurement of the refractive index of distilled water from the near-infrared region to the ultraviolet region. Applied Optics 46(18), 3811 to 3820 (2007), DOI 10.1364/AO.46.003811. File `database/data/main/H2O/nk/Daimon-20.0C.yml`, distilled water at 20.0 °C.
- N-BK7: SCHOTT AG, Optical glass data sheets, data sheet of SCHOTT N-BK 7, as of 2014, page 13 of the collection of 2017-01-20. The database takes the formula from the SCHOTT Zemax catalogue 2017-01-20b. Both are at https://refractiveindex.info/download/data/2017/. File `database/data/specs/schott/optical/N-BK7.yml`. The data sheet has no DOI.
- Fused silica: I. H. Malitson, Interspecimen comparison of the refractive index of fused silica. Journal of the Optical Society of America 55(10), 1205 to 1208 (1965), DOI 10.1364/JOSA.55.001205. File `database/data/main/SiO2/nk/Malitson.yml`, at 20 °C.
- Optical glasses: SCHOTT AG, the SCHOTT Zemax catalogue 2017-01-20b and the optical glass data sheets of 2017-01-20, at https://refractiveindex.info/download/data/2017/. Files `database/data/specs/schott/optical/<glass>.yml` for 26 glasses, from N-FK51A to N-SF66. `extract/glasses.csv` keeps, for each glass, $n_d$, the Abbe number $V_d$, the six Sellmeier coefficients and the range of the formula. The files themselves are not copied.
- Absorption of water: D. J. Segelstein, The complex refractive index of water, master's thesis, University of Missouri-Kansas City (1981). File `database/data/main/H2O/nk/Segelstein.yml`, liquid water at 25 °C, a table of $n$ and $\kappa$ that continues the table of Hale and Querry (1973). `extract/water-absorption.csv` keeps the 160 rows from 0.30 to 1.20 μm, with the absorption coefficient $\alpha = 4\pi\kappa/\lambda$ of the irradiance. The file itself is not copied.

Each file gives a Sellmeier formula with three or four terms. The water formula takes the wavelength in vacuum and gives the index relative to vacuum. The glass formulas take the wavelength in air and give the index relative to air. The database marked the files so in its release v2024-08-14.

The book uses the indices of `extract/indices.csv`. Chapter 2 compares the index of water at 650 nm, 1.33167, with the water tank lab. Chapter 6 takes the indices of N-BK7 and of water for the Brewster angle and the reflectance. Chapter 13 fits the Lorentz and Sellmeier models to the three curves, and draws the Abbe diagram of the 26 glasses of `extract/glasses.csv`. It also draws $\alpha$ of `extract/water-absorption.csv` against the measurements of Pope and Fry (1997), for the colour of water. Examples: N-BK7 has $n_d = 1.51680$, $n_F = 1.52238$ and $n_C = 1.51432$. Fused silica has $n_d = 1.45846$, and water has $n_D = 1.33335$ at 20 °C.

In the book: `refs/polyanskiy2024.yaml`, `refs/daimon2007.yaml`, `refs/schott2014nbk7.yaml`, `refs/schott2017catalogue.yaml`, `refs/malitson1965.yaml`, `refs/segelstein1981.yaml`, `refs/hale1973.yaml` and `refs/pope1997.yaml`.
