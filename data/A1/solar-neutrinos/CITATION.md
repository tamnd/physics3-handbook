# How to cite the data

The shapes of the spectra:

- pp, 13N, 15O and 17F: J. N. Bahcall, "Gallium solar neutrino experiments: Absorption cross sections, neutrino spectra, and predicted event rates", Physical Review C 56, 3391-3409 (1997), doi:10.1103/PhysRevC.56.3391, arXiv:hep-ph/9710491. These are the tables of the pp, 13N, 15O and 17F spectra (labels `ppnumerical`, `13Nnumerical`, `15Onumerical`, `17Fnumerical` in its source), each normalized per MeV, in steps of 5.0406, 14.264, 20.615 and 20.671 keV. Also from this paper: the gallium cross sections (`crosssummary`), the gallium threshold (233.2 keV), the 7Be line energies (861.8 + 1.28 = 863.1 keV, 89.7 percent; 384.3 + 1.24 = 385.5 keV, 10.3 percent) and the pep line (1.442232 MeV, 1.445 MeV in the Sun). Source read on 22 December 2026 from https://arxiv.org/e-print/hep-ph/9710491.
- 8B: W. T. Winter, S. J. Freedman, K. E. Rehm and J. P. Schiffer, "The 8B neutrino spectrum", Physical Review C 73, 025503 (2006), doi:10.1103/PhysRevC.73.025503, arXiv:nucl-ex/0406019. The table "The neutrino spectrum of 8B and its uncertainties" (`tab:nutable`), 0.1 to 15.5 MeV in steps of 0.1 MeV, "normalized to 1000 when integrated in terms of MeV". Source read on 22 December 2026 from https://arxiv.org/e-print/nucl-ex/0406019.
- hep: Bahcall's tabulation as copied into PEANUTS (M. Lucente, T. Gonzalo and others), `Data/hep_shape.csv`, commit d41ee993105f8873d65302533ec810df7edbc53f, whose header says "From J.N. Bahcall Phys. Rev. C, 56, 3391 (1997)". 1000 points in steps of 18.784 keV to the endpoint 18.784 MeV. Read on 22 December 2026 from https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/hep_shape.csv. The paper's source has no hep table, so this number set could not be checked against the paper; its integral (1.0000) and its mean energy (9.630 MeV against 9.628 in Bahcall 2002) agree.

Bahcall's own site (www.sns.ias.edu/~jnb/SNdata), which had all these tables, answered 403 on 22 December 2026. The pp table and the 8B table read from the papers are the same, number for number, as the copies in PEANUTS (`pp_shape.csv`, "downloaded from http://www.sns.ias.edu/~jnb/SNdata/ppspectrum.html", and `8B_shape_Winter_et_al.csv`), which the script also fetches.

The fluxes are those of the B16-GS98 model (N. Vinyoles et al., The Astrophysical Journal 835, 202 (2017), doi:10.3847/1538-4357/835/2/202), from `Data/fluxes_b16.dat` of PEANUTS at the same commit; see ../ssm-profile/CITATION.md.

Checks made by the script: each shape integrates to 1 per MeV (0.99999 to 1.00000); the mean energies are those of J. N. Bahcall, "The luminosity constraint on solar neutrino fluxes", Physical Review C 65, 025801 (2002), doi:10.1103/PhysRevC.65.025801, arXiv:hep-ph/0108148, Table I (pp 0.2667 against 0.2668, 13N 0.7062 against 0.706, 15O 0.9962 against 0.996, hep 9.630 against 9.628), except 8B: the Winter spectrum has a mean of 6.770 MeV, the older spectrum used by Bahcall 2002 6.735 MeV. 17F has a mean of 0.9976 MeV.

The predicted rates:

- Gallium: the cross sections of Bahcall 1997 times the B16 fluxes. Times the fluxes of BP00 (J. N. Bahcall, M. H. Pinsonneault and S. Basu, "Solar Models: Current Epoch and Time Dependences, Neutrinos, and Helioseismological Properties", The Astrophysical Journal 555, 990-1012 (2001), doi:10.1086/321493, arXiv:astro-ph/0010346, the table `tab:bestestimate`) they give the BP00 gallium rates of each source to the rounding, except 13N (3.31 for 3.4 SNU) and pep (2.86 for 2.8). B16-GS98: 125.6 SNU (pp 70.1, 7Be 35.4, 8B 13.1, pep 2.9, 15O 2.3, 13N 1.7).
- Chlorine: the BP00 chlorine rate of each source times the ratio of the B16 flux to the BP00 flux, so the rate per neutrino is that of BP00 (cross sections of Bahcall et al. 1996). B16-GS98: 7.86 SNU (8B 6.23, 7Be 1.19, pep 0.23, 15O 0.14, 13N 0.05, hep 0.03).
- The uncertainty given is that of the fluxes alone. The cross sections add more (for gallium, +32/-15 percent on 8B alone; Bahcall 1997).
- The second prediction, `pred_bs05op_gs98`: J. N. Bahcall, A. M. Serenelli and S. Basu, "10,000 Standard Solar Models: A Monte Carlo Simulation", The Astrophysical Journal Supplement Series 165, 400-431 (2006), doi:10.1086/504043, arXiv:astro-ph/0511337, the table "Standard Solar Model Predictions: measurable quantities" (`tab:standardmodelpredictions`), model BS05(OP): Cl 8.12 SNU, Ga 126.08 SNU, 8B 5.69e6 cm^-2 s^-1. Source read on 22 December 2026.

The measured results were typed by hand into `solar-neutrino-experiments-typed.csv` (in this folder) on 22 December 2026. Each was checked against the abstract or the text named in its column `checked_in`:

- Homestake: B. T. Cleveland, T. Daily, R. Davis Jr., J. R. Distel, K. Lande, C. K. Lee, P. S. Wildenhain and J. Ullman, "Measurement of the Solar Electron Neutrino Flux with the Homestake Chlorine Detector", The Astrophysical Journal 496, 505-526 (1998), doi:10.1086/305343. 2.56 +- 0.16 (stat) +- 0.16 (syst) SNU, 108 extractions, measuring "since 1970".
- Kamiokande: Y. Fukuda et al. (Kamiokande Collaboration), "Solar Neutrino Data Covering Solar Cycle 22", Physical Review Letters 77, 1683-1686 (1996), doi:10.1103/PhysRevLett.77.1683. Kamiokande II and III, 2079 days, January 1987 to February 1995: 2.80 +- 0.19 (stat) +- 0.33 (syst) x 10^6 cm^-2 s^-1.
- Super-Kamiokande: J. Hosaka et al. (Super-Kamiokande Collaboration), "Solar neutrino measurements in Super-Kamiokande-I", Physical Review D 73, 112001 (2006), doi:10.1103/PhysRevD.73.112001, arXiv:hep-ex/0508053. 1496 days, 31 May 1996 to 15 July 2001: 2.35 +- 0.02 (stat) +- 0.08 (syst) x 10^6 cm^-2 s^-1.
- GALLEX and GNO: M. Altmann et al. (GNO Collaboration), "Complete results for five years of GNO solar neutrino observations", Physics Letters B 616, 174-190 (2005), doi:10.1016/j.physletb.2005.04.068, arXiv:hep-ex/0504037. GALLEX and GNO together, 123 runs, 14 May 1991 to 9 April 2003: 69.3 +- 4.1 (stat) +- 3.6 (syst) SNU. (GNO alone 62.9 +5.5/-5.3 +- 2.5 SNU; GALLEX alone 77.5 +- 6.2 +4.3/-4.7 SNU.)
- SAGE: J. N. Abdurashitov et al. (SAGE Collaboration), "Measurement of the solar neutrino capture rate with gallium metal. III. Results for the 2002-2007 data-taking period", Physical Review C 80, 015807 (2009), doi:10.1103/PhysRevC.80.015807, arXiv:0901.2200. 168 extractions through December 2007: 65.4 +3.1/-3.0 (stat) +2.6/-2.8 (syst) SNU. (SAGE, GALLEX and GNO together: 66.1 +- 3.1 SNU.)
- SNO: Q. R. Ahmad et al. (SNO Collaboration), "Direct Evidence for Neutrino Flavor Transformation from Neutral-Current Interactions in the Sudbury Neutrino Observatory", Physical Review Letters 89, 011301 (2002), doi:10.1103/PhysRevLett.89.011301, arXiv:nucl-ex/0204008. 306.4 live days, 2 November 1999 to 28 May 2001, kinetic energy above 5 MeV, in 10^6 cm^-2 s^-1: CC 1.76 +0.06/-0.05 (stat) +- 0.09 (syst); ES 2.39 +0.24/-0.23 +- 0.12; NC 5.09 +0.44/-0.43 +0.46/-0.43; from the three, phi_e = 1.76 +- 0.05 +- 0.09 and phi_mu,tau = 3.41 +- 0.45 +0.48/-0.45.

The 8B fluxes of Kamiokande, Super-Kamiokande and the SNO CC and ES rows are the fluxes the experiments derive if all neutrinos stayed electron neutrinos, with the 8B shape; they are set against the B16 8B flux. Neutrino-electron scattering also sees muon and tau neutrinos, about a sixth as often, which is why ES lies between CC and NC.

`extract/solar-neutrino-spectrum.csv` has 597 rows for pp, 13N, 15O, 17F, hep and 8B. Two lines starting with `#` come first. The columns are:

- `source`: the reaction.
- `E_MeV`: the neutrino energy, in MeV.
- `P_per_MeV`: the shape, per MeV (integral 1). The first row of each source, E = 0 and P = 0, is added. hep is every tenth point of its table and the endpoint (101 rows). 8B is the Winter table divided by 1000.
- `dP_per_MeV_1sigma`: for 8B only, the 1-sigma change of P of Winter et al., with its sign (the shape moves; its integral stays 1).
- `flux_per_MeV_cm2_s`: the B16-GS98 flux times P, in cm^-2 s^-1 MeV^-1 at 1 au.

`extract/solar-neutrino-lines.csv` has the two 7Be lines and the pep line. The columns are `source`, `E_lab_MeV` (the energy in the laboratory), `E_sun_MeV` (in the Sun, raised by the thermal energy), `branch` (the share of the flux of that source) and `flux_cm2_s` (B16-GS98).

`extract/solar-neutrino-experiments.csv` has one row per result. The columns are:

- `experiment`, `reaction`, `quantity`, `unit`.
- `value`, `stat_plus`, `stat_minus`, `syst_plus`, `syst_minus`: as typed.
- `period`: the time of the data.
- `pred_b16_gs98`, `pred_b16_gs98_unc`: the B16-GS98 prediction in the same unit and its error from the fluxes alone. For SNO phi_mu,tau it is 0: without a change of flavour the Sun sends no muon or tau neutrinos.
- `ratio_meas_pred`: measured / predicted.
- `pred_bs05op_gs98`: Bahcall, Serenelli and Basu 2006.
- `ref`: the key of the paper in `refs/`. `doi`: its DOI.

The script prints (run of 22 December 2026): measured / predicted (B16-GS98) is 0.326 for Homestake, 0.513 for Kamiokande, 0.430 for Super-Kamiokande, 0.552 for GALLEX+GNO, 0.521 for SAGE, and 0.322 (CC), 0.438 (ES) and 0.932 (NC) for SNO. All neutrinos at 1 au: 6.54e10 cm^-2 s^-1 (pp 91.5 percent, 7Be 7.5, CNO 0.75, 8B 0.008); above the gallium threshold 68.4 percent, above the chlorine threshold (0.814 MeV, a standard value, not read from these sources) 7.4 percent, above 5 MeV 0.006 percent. 71.7 percent of the 8B neutrinos are above 5 MeV.

In the book: `refs/bahcall1997.yaml`, `refs/winter2006.yaml`, `refs/vinyoles2017.yaml`, `refs/bahcall2001.yaml`, `refs/bahcall2002.yaml`, `refs/bahcall2006.yaml`, `refs/cleveland1998.yaml`, `refs/fukuda1996.yaml`, `refs/hosaka2006.yaml`, `refs/altmann2005.yaml`, `refs/abdurashitov2009.yaml`, `refs/ahmad2002.yaml`; for the copies, `refs/gonzalo2024.yaml` (PEANUTS).
