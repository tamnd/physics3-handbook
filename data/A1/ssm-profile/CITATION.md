# How to cite the data

N. Vinyoles, A. M. Serenelli, F. L. Villante, S. Basu, J. Bergström, M. C. Gonzalez-Garcia, M. Maltoni, C. Peña-Garay and N. Song, "A New Generation of Standard Solar Models", The Astrophysical Journal 835, 202 (2017), doi:10.3847/1538-4357/835/2/202, arXiv:1611.09867. The model is B16-GS98: the GARSTEC code, the GS98 solar composition. The model files were published at http://www.ice.cat/personal/aldos/Solar_Data.html.

On 22 December 2026 that page could not be read: www.ice.cat no longer resolves, www.ice.csic.es/personal/aldos/Solar_Data.html and its files answer 404, and the Wayback Machine refused the host of the fetch (HTTP 429, every time). The files were read from copies, each fixed to one commit and checked by SHA-256:

- The structure: `data/solar_models/SolarModel_B16-GS98.dat` of SolarAxionFlux (S. Hoof and L. Thormaehlen), commit bea5b9c199fc907fa016b0aedc04b2cbabf99978. Read on 22 December 2026 from https://raw.githubusercontent.com/sebhoof/SolarAxionFlux/bea5b9c199fc907fa016b0aedc04b2cbabf99978/data/solar_models/SolarModel_B16-GS98.dat. The header names B16 and arXiv:1611.09867, "Structure and detailed composition of the GS98 model".
- The neutrino production and the fluxes: `Data/nudistr_b16_gs98.dat` and `Data/fluxes_b16.dat` of PEANUTS (M. Lucente, T. Gonzalo and others), commit d41ee993105f8873d65302533ec810df7edbc53f. Read on 22 December 2026 from https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/.

The copies come from two groups and agree with each other and with the paper: the temperatures of the two files at the same radius agree to 0.05 percent; the surface helium (0.2426), the central helium (0.6328) and the central metals (0.0200) of the structure are those of Table 4 of the paper (`tab:ssmres` in its source); the fluxes are those of its Table 6 (`tab:neutrinos`), except one. The 17F flux is 5.28e6 in fluxes_b16.dat and 5.29e6 in the paper; the extract keeps 5.28e6. The source of the paper was read on 22 December 2026 from https://arxiv.org/e-print/1611.09867v4.

SolarAxionFlux calls its models "adjusted" without saying how. The structure file agrees with the paper and with the PEANUTS file wherever they can be compared.

The model files give mass, radius and luminosity in solar units. The script takes R_sun = 6.9598e10 cm and M_sun = 1.989e33 g (the values of the Bahcall and GARSTEC models; the BS05 file in SolarAxionFlux gives the same R_sun), and L_sun = 3.8418e33 erg/s, the luminosity B16 is calibrated to (Table 3 of the paper). With these, the integral of 4 pi r^2 rho gives 0.9999 M_sun, and the pressure drop over each of six spans from the centre to 0.99 R_sun equals the integral of G m rho / r^2 to 0.04 percent. The luminosity column of the structure file ends at 0.99891 at the surface, not 1; the extract keeps it as given.

The pp and CNO luminosities are an estimate made by the script. It uses the energy left in the Sun per neutrino of each kind, alpha, from J. N. Bahcall, "The luminosity constraint on solar neutrino fluxes", Physical Review C 65, 025801 (2002), doi:10.1103/PhysRevC.65.025801, Table I and the equation labelled alphaf17 in its source (pp 13.0987, pep 11.9193, hep 3.7370, 7Be 12.6008, 8B 6.6305, 13N 3.4577, 15O 21.5706, 17F 2.363 MeV), checked in its arXiv source by ../solar-neutrinos/fetch.py. The sum of alpha times flux is 0.9999 L_sun, of which the CNO cycle is 0.63 percent. Bahcall, Serenelli and Basu (2006) give 0.78 percent for their GS98 model BS05(OP). Inside a radius r the estimate counts each neutrino where it is made. Away from the centre the pp chain is not in equilibrium, so the sum differs from L(r) by up to 0.0034 L_sun (at r = 0.09 R_sun); at the surface the sum is 0.9999 L_sun and the L column 0.9989.

`extract/ssm-b16-gs98-profile.csv` has the innermost row (r = 0.0005) and every fifth row from r = 0.0025 to 1 (401 rows). Two lines starting with `#` come first. The columns are:

- `r_R`: radius / R_sun.
- `m_M`: mass inside r / M_sun.
- `T_K`: temperature, in K.
- `rho_kg_m3`: density, in kg/m^3 (g/cm^3 times 1000).
- `P_Pa`: pressure, in Pa (dyn/cm^2 times 0.1).
- `L_Lsun`: luminosity through the sphere of radius r / L_sun, as given.
- `X_H1`, `Y_He4`: mass fractions of hydrogen and of helium-4. Helium-3 (up to 0.0032, at 0.28 R_sun) and the metals are left out; at the centre Z = 1 - X - Y - X(3He) = 0.0200.
- `Lpp_Lsun_est`, `Lcno_Lsun_est`: the luminosity of the pp chain and of the CNO cycle made inside r, in L_sun, estimated as above.

`extract/ssm-b16-gs98-neutrino-fluxes.csv` has one row per kind of neutrino (pp, pep, hep, 7Be, 8B, 13N, 15O, 17F). The columns are:

- `source`: the reaction.
- `flux_cm2_s`: the B16-GS98 flux at 1 au, in cm^-2 s^-1.
- `frac_unc_1sigma`: the 1-sigma model error, as a fraction.
- `mean_E_nu_MeV`: the mean neutrino energy (Bahcall 2002, Table I; 7Be: the mean of its two lines; 17F: 0.998, the mean of its spectrum in Bahcall 1997, which ../solar-neutrinos computes as 0.9976).
- `alpha_MeV`: the energy left in the Sun per neutrino (Bahcall 2002).
- `r10_R`, `r50_R`, `r90_R`: the radius inside which 10, 50 and 90 percent of the neutrinos of that kind are made.

`extract/ssm-b16-gs98-neutrino-production.csv` has every second row of nudistr_b16_gs98.dat, r = 0.001 to 0.5 (500 rows). The columns are `r_R` and `dF_<kind>_dr` for each kind: the fraction of the neutrinos of that kind made per unit r/R_sun. Each column, summed over all 1000 rows of the source times 0.0005, gives 0.9999 to 1.0000.

The script prints (run of 22 December 2026): at the innermost row T = 1.560e7 K, rho = 1.508e5 kg/m^3, P = 2.314e16 Pa, X = 0.3472 (Y = 0.6328, Z = 0.0200); 50, 90 and 99 percent of the luminosity made inside 0.107, 0.183 and 0.256 R_sun; the base of the convection zone at 0.7120 R_sun (paper: 0.7116 +- 0.0048), where T = 2.20e6 K and rho = 192 kg/m^3; at 0.25 R_sun, m = 0.4805 M_sun and L = 0.9862 L_sun; the mean density 1408.5 kg/m^3.

In the book: `refs/vinyoles2017.yaml` and `refs/bahcall2002.yaml`; for the copies, `refs/hoof2021.yaml` (SolarAxionFlux, which asks that arXiv:2101.08789 be cited) and `refs/gonzalo2024.yaml` (PEANUTS); for the CNO share, `refs/bahcall2006.yaml`.
