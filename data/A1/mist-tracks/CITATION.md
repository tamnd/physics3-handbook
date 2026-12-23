# How to cite the data

The tracks are MIST v1.2 (MESA Isochrones and Stellar Tracks), computed with the stellar evolution code MESA (revision 7503). The MIST website (https://mist.science/references.html, read on 23 December 2026) asks every publication that uses the models to cite:

- A. Dotter, "MESA Isochrones and Stellar Tracks (MIST) 0: Methods for the Construction of Stellar Isochrones", The Astrophysical Journal Supplement Series 222, 8 (2016), doi:10.3847/0067-0049/222/1/8, arXiv:1601.05144.
- J. Choi, A. Dotter, C. Conroy, M. Cantiello, B. Paxton and B. D. Johnson, "MESA Isochrones and Stellar Tracks (MIST). I. Solar-scaled Models", The Astrophysical Journal 823, 102 (2016), doi:10.3847/0004-637X/823/2/102, arXiv:1604.08592.

The same page lists two papers on MIST version 2 (Dotter et al. 2026 and Bauer et al. 2025, without volume or page); they do not apply to v1.2.

The grid: [Fe/H] = 0, [alpha/Fe] = 0, initial rotation v/vcrit = 0.4 (the default of MIST; MIST turns the rotation off at low mass, and at EEP 214, just after the ZAMS, the surface rotation speed of the 1 solar mass track is 0, while the 2, 5 and 15 solar mass tracks have v/vcrit = 0.43, 0.44 and 0.40), initial helium Y = 0.2703 and metals Z = 0.0142857 (scaled to the solar abundances of Asplund et al. 2009, as the MIST home page says). Read on 23 December 2026 from:

- https://mist.science/data/tarballs_v1.2/MIST_v1.2_feh_p0.00_afe_p0.0_vvcrit0.4_EEPS.txz (the old address on waps.cfa.harvard.edu/MIST redirects there), members `00100M.track.eep`, `00200M.track.eep`, `00500M.track.eep` and `01500M.track.eep`, and `02400M.track.eep` and `02600M.track.eep` for the check below. The column names and the phase codes are those of `README_tables.pdf` in the same tarball (Table I and Table II).
- The grid has no 25 solar mass track (above 20 solar masses it has 22, 24, 26 and so on). The 25 solar mass track was made by the MIST web interpolator, https://mist.science/interp_tracks.html (version 1.2, v/vcrit = 0.4, single mass 25, [Fe/H] = 0, theoretical output), which interpolates in mass between the grid tracks at each EEP. At every primary EEP its age and mass lie between those of the 24 and 26 solar mass tracks. The book should say that this track is interpolated.

## The phase codes

MIST gives each row a phase code (`README_tables.pdf`, Table I, column `phase`, "FSPS phase type"):

- -1 PMS: pre-main sequence, from the first model to the zero-age main sequence.
- 0 MS: main sequence, to the end of core hydrogen burning (centre hydrogen 1e-12).
- 2 RGB: for the stars of 1, 2 and 5 solar masses, the subgiant branch and the red giant branch together, up to the tip of the red giant branch; for 15 and 25 solar masses, the crossing after the main sequence up to the ignition of helium in the core. MIST does not split off the subgiant branch.
- 3 CHeB: core helium burning (for the 1 solar mass star it starts with the helium flash at the tip of the red giant branch).
- 4 EAGB: early asymptotic giant branch, from the end of core helium burning to the first thermal pulse. For 15 and 25 solar masses, from the end of core helium burning to the ignition of carbon.
- 5 TPAGB: thermally pulsing asymptotic giant branch. For 15 and 25 solar masses only the last row (EEP 808, carbon ignition, which MIST calls C-burn) has this code.
- 6 postAGB: from the end of the AGB through the planetary nebula phase to the start of the white dwarf cooling track (the last row, EEP 1710).
- 9 WR (Wolf-Rayet) does not occur in these five tracks. There is no separate white dwarf code: the white dwarf is the last row of the low-mass tracks.

The primary EEPs (equivalent evolutionary points, Table II of `README_tables.pdf`): 1 start of the pre-main sequence, 202 ZAMS, 353 IAMS (centre hydrogen 0.3), 454 TAMS, 605 tip of the red giant branch (for massive stars, the ignition of helium), 631 ZACHeB (zero-age horizontal branch for low-mass stars), 707 TACHeB (end of core helium burning), and then for the low-mass type 808 TPAGB, 1409 post-AGB, 1710 start of the white dwarf cooling sequence; for the high-mass type 808 carbon burning, where the track ends. MIST codes the row at EEP 605 as CHeB.

## The files

`extract/track-1.0.csv`, `track-2.0.csv`, `track-5.0.csv`, `track-15.0.csv` and `track-25.0.csv` hold one track each. A line starting with `#` comes first. The columns (Table I of `README_tables.pdf`):

- `eep`: the EEP number (the row number of the source file).
- `star_age`: age, in years.
- `star_mass`: mass, in solar masses.
- `log_L`: log10 of the luminosity in solar units.
- `log_Teff`: log10 of the effective temperature in K.
- `log_R`: log10 of the radius in solar units.
- `phase`: the phase code above.
- `center_h1`, `center_he4`: mass fractions of hydrogen and helium-4 at the centre.
- `log_center_T`: log10 of the central temperature in K. `log_center_Rho`: log10 of the central density in g/cm^3.
- `he_core_mass`, `c_core_mass`: mass of the helium-rich and of the carbon-rich core, in solar masses.
- `surface_he4`: mass fraction of helium-4 at the surface.

The EEP files give no core radius, so the set has none.

The tracks of 15 and 25 solar masses have all 808 rows. The tracks of 1, 2 and 5 solar masses (1710 rows in the source) keep 1460: on the pre-main sequence (EEP 2 to 201) and after the AGB (EEP 1410 to 1709) every even EEP is left out, except the primary EEPs, the first and last row of each phase, the rows of `events.csv` and the rows of the largest and smallest log L, log R and log Teff. The main sequence, the giant branches, core helium burning and the thermal pulses keep every row.

`extract/phases.csv` has one row per track and phase. The columns are:

- `initial_mass`, `phase`, `phase_name`.
- `eep_start`: the first EEP with this code. `eep_end`: the first EEP of the next phase, or the last EEP of the track.
- `age_start_yr`, `age_end_yr`: the ages at those EEPs. `duration_yr`: their difference. The durations of a track add up to its last age.
- `mass_start`, `mass_end`: the mass at those EEPs.
- `log_L_max`, `log_R_max`: the largest log L and log R from `eep_start` to `eep_end`, both included. So the RGB row includes its tip (EEP 605), and the CHeB row of the low-mass stars has the same maximum, reached at its first point.
- `final_mass`: the mass at the last row of the track (for 1, 2 and 5 solar masses the mass of the white dwarf; for 15 and 25 the mass at carbon ignition).

`extract/events.csv` has the state of each star at the primary EEPs (`PMS_start`, `ZAMS`, `IAMS`, `TAMS`, `RGB_tip`, `ZACHeB`, `TACHeB`, `TPAGB_start`, `postAGB_start`, `WD_cooling_start`, or `C_burn_start` for 15 and 25 solar masses) and at the largest luminosity and radius on the red giant branch (EEP 454 to 605: `RGB_max_L`, `RGB_max_R`), on the AGB (EEP 707 to 1409, only for 1, 2 and 5 solar masses: `AGB_max_L`, `AGB_max_R`), after the ZAMS (`max_L_after_ZAMS`, `max_R_after_ZAMS`) and at the last row (`final`). The columns are `initial_mass`, `event`, `eep`, `phase`, and `star_age`, `star_mass`, `log_L`, `log_Teff`, `log_R`, `he_core_mass`, `c_core_mass`, `center_h1`, `center_he4`, `log_center_T`, `log_center_Rho` as above. On the thermally pulsing AGB the luminosity and radius rise and fall with each pulse; `AGB_max_L` is the brightest row of the track, not a smooth tip.

The script prints (run of 23 December 2026), for the 1 solar mass star: the main sequence ends (TAMS) at 9.919 Gyr; the subgiant and red giant branch (phase 2) lasts 1.417 Gyr; at the tip of the red giant branch (EEP 605, 11.336 Gyr) L = 2387 L_sun, R = 172.7 R_sun, Teff = 3070 K, M = 0.9536 M_sun and the helium core 0.4723 M_sun; core helium burning lasts 111.4 Myr; the brightest row of the AGB (EEP 1338, 11.4628 Gyr) has L = 5657 L_sun, R = 352.3 R_sun and M = 0.7378 M_sun; the white dwarf has 0.5398 M_sun. For 15 solar masses the main sequence lasts 12.68 Myr, core helium burning 1.379 Myr, and the largest radius is 974 R_sun (at carbon ignition); for 25 solar masses 7.158 Myr, 0.712 Myr and 1050 R_sun.

In the book: `refs/choi2016.yaml`, `refs/dotter2016.yaml` and `refs/mist2026.yaml`.
