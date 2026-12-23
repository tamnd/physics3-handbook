# How to cite the data

S. E. Woosley, A. Heger and T. A. Weaver, "The evolution and explosion of massive stars", Reviews of Modern Physics 74, 1015 to 1071 (2002), doi:10.1103/RevModPhys.74.1015. Table I, "Burning stages of stars", pages 1018 and 1019.

The numbers come from the models of stars of solar metallicity that the paper computes with the code KEPLER. For each initial mass and each burning stage (hydrogen, helium, carbon, neon, oxygen, silicon) the table gives the temperature and the density at the centre, the mass, the luminosity and the radius of the star, and the time that the stage lasts in the centre. The table also has a model of 1 solar mass (from other papers) and two of 75 solar masses; this set leaves them out.

`extract/burning-stages.csv` has one row for each mass (13, 15, 20, 25 solar masses) and each stage. The columns are:

- `mass_initial_msun`: the mass at birth, in solar masses.
- `stage`: the fuel burnt in the centre.
- `T_c_K`, `rho_c_kg_m3`: the temperature and the density at the centre, in K and kg/m^3.
- `mass_msun`: the mass of the star during the stage, in solar masses (it falls as the star loses mass in its wind).
- `L_lsun`, `R_rsun`: the luminosity and the radius, in units of the Sun.
- `duration`, `duration_unit`: the time that the stage lasts, as the paper gives it (Myr, kyr, yr, or d for days).
- `duration_yr`: the same in years (Julian years of 365.25 days).

In the book: `refs/woosley2002.yaml`.
