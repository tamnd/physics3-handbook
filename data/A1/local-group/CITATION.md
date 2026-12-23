# How to cite the data

Alan W. McConnachie, "The observed properties of dwarf galaxies in and around the Local Group", The Astronomical Journal 144, 4 (2012), doi:10.1088/0004-6256/144/1/4, arXiv:1204.1562. The catalogue is taken from VizieR (CDS), J/AJ/144/4/catalog, "Properties of dwarf galaxies in the Local Group (McConnachie+, 2012)", which joins Tables 1 to 5 of the paper. The query is in `fetch.py`; it was run on 2026-12-23.

`extract/local-group.csv` has one row per galaxy (102 rows). The columns, with the VizieR names in brackets:

- `subgroup` (SubG): MW, M31 or Rest, the group the galaxy belongs to in the catalogue.
- `assoc` (n_Name): G for a galaxy bound to the Milky Way, A to M31, L to the Local Group, N for a near neighbour outside it.
- `name` (Name), `type` (MType): the name and the Hubble type.
- `glon_deg`, `glat_deg` (GLON, GLAT): Galactic longitude and latitude.
- `d_kpc`, `d_err_plus_kpc`, `d_err_minus_kpc` (D, E_D, e_D): the distance from the Sun and its errors, in kpc.
- `hrv_km_s` (HRV): the radial velocity seen from the Sun, in km/s.
- `abs_v_mag` (VMag): the absolute magnitude in V.
- `r_half_pc` (R2): the radius that holds half the light, in pc.
- `mass_star_1e6_msun` (Mass): the mass in stars, in millions of solar masses.

The Milky Way has no distance in the catalogue (its row gives the place of Sgr A*), and M31 (Andromeda) has no absolute magnitude, half-light radius or stellar mass in it. The figure places the Milky Way at the Galactic centre, 8 kpc from the Sun, a round value that is not from the catalogue.

In the book: `refs/mcconnachie2012.yaml`.
