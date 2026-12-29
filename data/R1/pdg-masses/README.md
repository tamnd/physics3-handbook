# Masses and widths of particles, PDG 2024

The file of `extract/` is a table of **measured** values. It holds the masses and widths of 19 particles from the Review of Particle Physics of 2024 of the Particle Data Group, as the table `mass_width_2024.txt` gives them, which the Particle Data Group made from the Review on 31 May 2024 for computer programs. The content of the Review is under CC BY 4.0 (LICENSE.md), and CITATION.md says how to cite it.

- `extract/masses.csv`: one row for each particle. The columns are `particle` (the name in the book), `mc_id` (the Monte Carlo number of the Review, which finds the row in the table), `mass_GeV` and `mass_err_GeV` (the mass and its error in GeV, as printed), `width_GeV` and `width_err_GeV` (the decay width and its error in GeV, empty where the table gives none) and `listing` (the section of the Particle Listings of the Review in which the particle stands).

The rows are the photon, the Z and the W, the electron and the muon, the charged and neutral pions, the eta, the rho(770), the omega(782), the phi(1020), the charged kaon, the J/psi(1S), the psi(2S), the three Upsilon states, the proton and the neutron. The photon has the mass 0 in the table; the Review gives an upper limit for it in the listing of the photon.

A check. The proton mass is 0.93827208816 GeV and the electron mass 0.51099895000 MeV, the same as the values of CODATA 2018. The muon mass, 105.6583755 MeV, and the charged pion mass, 139.57039 MeV, give the momentum of the muon in the decay of a pion at rest, 29.79 MeV/c.

R1, Chapter 9 uses the table for the masses of the particles of its decays, thresholds and peaks, and compares the peaks of `data/R1/cms-dimuons` with it.

Run `python fetch.py` (standard library only) to fetch the table again and write the extract; `SHA256SUMS` checks it.
