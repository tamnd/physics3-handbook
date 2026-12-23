# How to cite the data

Masses, radii and effective temperatures of white dwarfs measured without a model of the white dwarf: three in nearby visual binaries and 26 in eclipsing binaries. `fetch.py` read them on 22 December 2026 from the LaTeX sources of the arXiv e-prints (https://arxiv.org/src/<id>v1, version 1, the only version of each). It checks the SHA-256 of each archive against the value in `fetch.py`.

The papers:

- H. E. Bond, G. H. Schaefer, R. L. Gilliland, J. B. Holberg, B. D. Mason, I. W. Lindenblad, M. Seitz-McLeese, W. D. Arnett, P. Demarque, F. Spada, P. A. Young, M. A. Barstow, M. R. Burleigh and D. Gudehus, "The Sirius System and Its Astrophysical Puzzles: Hubble Space Telescope and Ground-based Astrometry", The Astrophysical Journal 840, 70 (2017), doi:10.3847/1538-4357/aa6af8, arXiv:1703.10625.
- H. E. Bond, P. Bergeron and A. Bédard, "Astrophysical Implications of a New Dynamical Mass for the Nearby White Dwarf 40 Eridani B", The Astrophysical Journal 848, 16 (2017), doi:10.3847/1538-4357/aa8a63, arXiv:1709.00478.
- H. E. Bond, R. L. Gilliland, G. H. Schaefer, P. Demarque, T. M. Girard, J. B. Holberg, D. Gudehus, B. D. Mason, V. Kozhurina-Platais, M. R. Burleigh, M. A. Barstow and E. P. Nelan, "Hubble Space Telescope Astrometry of the Procyon System", The Astrophysical Journal 813, 106 (2015), doi:10.1088/0004-637X/813/2/106, arXiv:1510.00485.
- S. G. Parsons, B. T. Gänsicke, T. R. Marsh et al. (20 authors), "Testing the white dwarf mass-radius relationship with eclipsing binaries", Monthly Notices of the Royal Astronomical Society 470, 4473-4492 (2017), doi:10.1093/mnras/stx1522, arXiv:1706.05016.

The DOIs were checked on Crossref. The arXiv sources have no page numbers of the journal, so the places below are tables and sections, numbered as in the papers.

Where each value comes from:

- Sirius B (`bond2017`): the mass, 1.018 +/- 0.011 solar masses, from Table 6, "Dynamical Masses for Sirius System" (discussed in Section 6.2). The effective temperature, 25,369 +/- 46 K, and the radius, 0.008098 +/- 0.000046 solar radii, from Section 8, "Astrophysics of the White Dwarf Sirius B". The paper says that these two errors are internal errors of the model fits and do not include the modestly larger systematic errors. Table 1 of Bond, Bergeron and Bédard (2017) gives the same numbers; `fetch.py` checks this.
- 40 Eridani B (`bond2017b`): all three values from Table 1, "Astrophysical Parameters for White Dwarfs in Nearby Visual Binaries" (in Section 6.3): 17,200 +/- 110 K, 0.01308 +/- 0.00020 solar radii, 0.573 +/- 0.018 solar masses. The mass is the one of the new orbit of Mason et al. (2017), which Section 3, "A New Dynamical Mass", describes; the temperature and radius come from Section 4, "Astrophysical Parameters of 40 Eri B". `fetch.py` checks that the text of Sections 3 and 4 gives the same numbers.
- Procyon B (`bond2015`): the mass, 0.592 +/- 0.006 solar masses, from Table 10, "Dynamical Masses for Procyon System" (discussed in Section 5.4). The effective temperature, 7740 +/- 50 K, which the paper takes from Provencal et al. (2002), and the radius, 0.01232 +/- 0.00032 solar radii, the radius of Provencal et al. (2002) scaled to the new parallax, from Section 8.1, "Testing White-Dwarf Physics". Table 1 of Bond, Bergeron and Bédard (2017) gives the same numbers; `fetch.py` checks this.
- The 26 eclipsing binaries (`parsons2017`): Table 2 of Parsons et al. (2017), "White dwarf mass-radius measurements obtained from eclipsing binaries", which is in Section 6, "Results", with the references of its last column read from the bibliography of the e-print. 16 rows are measured in that paper (reference 1, "This paper"); the other 10 are compiled from earlier papers, named in the column `primary_ref`.

Table 1 of Bond, Bergeron and Bédard (2017) also lists Stein 2051 B, whose mass (0.675 +/- 0.051) comes from gravitational lensing (Sahu et al. 2017). It is not in the extract. A later note, H. E. Bond et al., "Final Hubble Space Telescope Astrometry of the Procyon Binary System", Research Notes of the AAS 2, 147 (2018), doi:10.3847/2515-5172/aad9a4, updates the orbit of Procyon; the extract keeps the values of the 2015 paper.

`extract/white-dwarfs.csv` has one row per white dwarf. The values are kept as printed in the papers, with the comma of the thousands dropped. Every error in the sources is symmetric, one number after the plus-minus sign, so there is one error column per quantity; there are no asymmetric errors to handle. The columns are:

- `name`: the name used in the paper.
- `mass`, `mass_err`: the mass and its 1-sigma error, in solar masses.
- `radius_rsun`, `radius_err`: the radius and its error, in solar radii.
- `teff`, `teff_err`: the effective temperature and its error, in kelvin.
- `source_key`: the key of the paper the row is read from, as in `refs/`.
- `method`: how the mass and radius were measured. For the visual binaries the mass comes from the orbit and the parallax, and the radius from the flux of the star, its temperature and the parallax. For the eclipsing binaries the mass and radius come from the light curve of the eclipse and the radial velocities of both stars.
- `p_orb_h`: the orbital period in hours, for the eclipsing binaries (column 3 of Table 2); empty for the visual binaries.
- `primary_ref`: the paper where the values were first measured. For the eclipsing binaries this is the reference of the last column of Table 2, with its journal, volume, page and DOI.

In the book: `refs/bond2017.yaml`, `refs/bond2017b.yaml`, `refs/bond2015.yaml` and `refs/parsons2017.yaml`.
