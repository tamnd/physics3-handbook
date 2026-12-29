---
title: Indices and lines
---

These two tables collect the numbers of light and matter that the chapters use most. The first gives the index of common materials at the three lines that name the dispersion of a glass. The second gives the wavelengths of the lines of the labs and the examples, in air and in vacuum.

## Indices of common materials

| Material | $n_\mathrm{F}$, \qty{486.13}{nm} | $n_\mathrm{d}$, \qty{587.56}{nm} | $n_\mathrm{C}$, \qty{656.27}{nm} | $V_\mathrm{d}$ | Source |
| --- | --- | --- | --- | --- | --- |
| N-FK51A, a crown of low dispersion | 1.49056 | 1.48656 | 1.48480 | 84.5 | [@schott2017catalogue] |
| N-BK7, the common crown | 1.52238 | 1.51680 | 1.51432 | 64.2 | [@schott2014nbk7] |
| N-F2, a flint | 1.63208 | 1.62005 | 1.61506 | 36.4 | [@schott2017catalogue] |
| N-SF11, a dense flint | 1.80651 | 1.78472 | 1.77596 | 25.7 | [@schott2017catalogue] |
| N-SF66, a very dense flint | 1.95459 | 1.92286 | 1.91039 | 20.9 | [@schott2017catalogue] |
| fused silica | 1.46313 | 1.45846 | 1.45637 | 67.8 | [@malitson1965] |
| water at \qty{20}{°C} | 1.33749 | 1.33340 | 1.33151 | 55.8 | [@daimon2007] |
| air at \qty{15}{°C} and \qty{101325}{Pa} | 1.000279 | 1.000277 | 1.000276 | | [@edlen1966] |

: The index of common materials at the F, d and C lines, from the Sellmeier fits of @sec:lim-dispersion as the data set `refractive-index` gives them [@polyanskiy2024], and the Abbe number $V_\mathrm{d}$ of @eq:lns-abbe. The glasses are relative to air, at the wavelengths in air. Water and air are relative to vacuum, at the same lines. {#tbl:e3-indices}

The index of a glass relative to vacuum is larger by the factor $n_\mathrm{air} = 1.000277$, which changes the fourth decimal place. The catalogues of glass work in air because lenses work in air. The two crowns and the three flints span the chart of @fig:lim-abbe from one end to the other.

## Lines of the labs and the examples

| Line | In air (nm) | In vacuum (nm) | Chapters |
| --- | --- | --- | --- |
| mercury, violet, h | 404.6565 | 404.7708 | 12, 13 |
| mercury, blue, g | 435.8335 | 435.9560 | 12, 13 |
| hydrogen, H$\beta$, the F line | 486.135 | 486.271 | 3, 6, 12, 13 |
| mercury, green, e | 546.0750 | 546.2268 | 8, 12, 13 |
| mercury, yellow | 576.9610 | 577.1210 | 8, 12 |
| mercury, yellow | 579.0670 | 579.2276 | 8, 12, 13 |
| helium, the d line | 587.5618 | 587.7246 | 3, 6, 12, 13 |
| sodium, D2 | 588.9950 | 589.1582 | 8, 9, 12, 13 |
| sodium, D1 | 589.5924 | 589.7558 | 8, 9, 12 |
| neon, the line of the helium-neon laser | 632.816 | 632.991 | 1, 5 to 12 |
| hydrogen, H$\alpha$, the C line | 656.279 | 656.460 | 3, 6, 12, 13 |
| helium, red | 667.8151 | 667.9995 | 12 |

: The lines of the book. The wavelengths in air are those of the NIST Atomic Spectra Database for standard air [@kramida2026], and the wavelengths in vacuum follow from them with Edlén's formula for the index of air [@edlen1966]. {#tbl:e3-lines}

The catalogues of glass take the F and C lines at \qty{486.1327}{nm} and \qty{656.2725}{nm}, a few thousandths of a nanometre from the measured lines of hydrogen, and @tbl:e3-indices uses these values. The lines in air differ from those in vacuum by $(n_\mathrm{air} - 1)\lambda$, about \qty{0.16}{nm} in yellow light. This is a quarter of the gap between the two D lines, so a spectrometer that splits the D lines must say which of the two it reads. The DVD spectrometer of @sec:grt-dvd-lab is calibrated with lines in air, so it reads wavelengths in air.
