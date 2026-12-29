# How to cite the data

CMS Collaboration, T. McCauley, "Datasets derived from the Run2011A SingleElectron, SingleMu, DoubleElectron, and DoubleMu primary datasets", CERN Open Data Portal, record 545 (2017), file `Dimuon_DoubleMu.csv`. https://opendata.cern.ch/record/545, accessed 29 December 2026.

The extract `extract/masses.csv` holds the invariant mass of the two muons of all 100 000 events of the file, to 4 significant figures. The extract `extract/events.csv` holds the energies, momenta and charges of the two muons and the invariant mass for the first 4000 events, as printed. Energies, momenta and masses are in GeV. `fetch.py` downloads the file, checks its SHA-256 sum, checks that all pairs have opposite charges and that the mass rebuilt from the energies and momenta agrees with the column `M` to 0.02 GeV, counts the events in the peaks, and writes the extract.

The uncertainty. The file gives no uncertainty for the energies and momenta. R1 Chapter 9 measures the widths of the peaks in these events. The natural widths of the J/psi and of the Upsilon states are below 0.3 MeV (`data/R1/pdg-masses`), so their peaks are as wide as the resolution of the detector; the Z has a natural width of 2.5 GeV. The record says that the events are a subset of the information of each event and are not suitable for a full physics analysis.

In the book: `refs/mccauley2017.yaml`.

Downloaded for Physics 3.0, volume R1, chapter 9, and checked by `fetch.py`.
