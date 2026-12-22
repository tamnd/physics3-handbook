# Citation

J. H. Hubbell and S. M. Seltzer, *Tables of X-Ray Mass Attenuation Coefficients and Mass Energy-Absorption Coefficients from 1 keV to 20 MeV for Elements Z = 1 to 92 and 48 Additional Substances of Dosimetric Interest*, version 1.4, NIST Standard Reference Database 126 (National Institute of Standards and Technology, Gaithersburg, MD, 2004). doi:[10.18434/T4D01F](https://doi.org/10.18434/T4D01F). Table 4, "Air, Dry (Near Sea Level)": <https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/air.html>, accessed 2026-12-22.

The book reference is `hubbell2004` in `refs/`.

- `extract/air.csv` holds every row of the table, from 1 keV to 20 MeV: the photon energy in keV, the mass attenuation coefficient mu/rho and the mass energy-absorption coefficient mu_en/rho, both in cm^2/g. The table gives the energy in MeV; `fetch.py` writes it in keV.

Written by `fetch.py` for Physics 3.0, volume A1, chapter 4.
