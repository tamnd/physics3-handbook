# Pairs of muons from CMS, 2011

The files of `extract/` are a **measurement**, not a simulation. They come from the file `Dimuon_DoubleMu.csv` of record 545 of the CERN Open Data Portal: 100 000 events that the CMS detector recorded in 2011 in collisions of protons at 7 TeV, each with two muons, prepared for teaching by Thomas McCauley. The record is under CC0 1.0 (LICENSE.md), and CITATION.md says how to cite it.

**How the events were chosen.** The events come from the DoubleMu primary data set, which the triggers for two muons filled. CERN kept an event if it had two muons, both with |eta| < 2.4, at least one of them a global muon (seen in the tracker and in the muon chambers), of opposite charge, with an invariant mass between 0.3 GeV and 300 GeV. So the file is not a fair sample of what the collisions make. The triggers favour some masses over others, and the heights of the peaks are not the rates at which the particles are made. The record also says that the files hold a part of the information of each event and do not suit a full physics analysis.

- `extract/masses.csv`: the invariant mass `M_GeV` of all 100 000 pairs, in GeV, to 4 significant figures, in the order of the file. You choose the bins.
- `extract/events.csv`: the first 4000 events of the file, in the order of the file and not chosen in any other way. The columns are the run `Run` and the number `Event` that CMS gave the event, the energy `E1` and the momentum `px1`, `py1`, `pz1` of the first muon in GeV and its charge `Q1` in units of e, the same for the second muon, and the invariant mass `M` in GeV, all as the file prints them.

The counts in the windows of the three peaks, including the background below them, are these:

| window | masses.csv | events.csv | events.csv above the background |
|---|---|---|---|
| J/psi, 2.9 to 3.3 GeV | 8017 | 204 | about 184 |
| Upsilon states, 9.2 to 10.6 GeV | 9394 | 427 | about 200 |
| Z, 80 to 100 GeV | 5174 | 191 | about 180 |

The background comes from the counts in two side bands of the same total width as the window: 2.7 to 2.9 and 3.3 to 3.5 GeV, 8.5 to 9.2 and 10.6 to 11.3 GeV, and 60 to 80 and 100 to 120 GeV with half weight.

A check. The mass computed from the columns, M = sqrt((E1 + E2)^2 - |p1 + p2|^2), agrees with the column `M` for all 4000 events to 0.017 GeV. The largest difference is at M = 3.1505 GeV, where the computed mass is 3.1675 GeV. The file prints energies and momenta to 0.1 MeV, and for a muon of 137 GeV the difference E^2 - p^2 loses most of its digits; 136 of the 4000 masses differ by more than one part in 1000, almost all of them below 3.5 GeV.

R1, Chapter 9 finds the J/psi, the Upsilon states and the Z in these files and compares their masses with `data/R1/pdg-masses`.

Run `python fetch.py` (standard library only) to fetch the file again and write the extract; `SHA256SUMS` checks it.
