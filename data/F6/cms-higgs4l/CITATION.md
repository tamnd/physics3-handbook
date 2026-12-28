# How to cite the data

T. McCauley, "Higgs candidate events from CMS 2011 and 2012 open data release selected in the Higgs-to-four-lepton analysis example", CERN Open Data Portal, record 5200 (2019). doi:10.7483/OPENDATA.CMS.YGG7.333M.

The selection is that of N. Z. Jomhari, A. Geiser and A. A. Bin Anuar, "Higgs-to-four-lepton analysis example using 2011-2012 data", CERN Open Data Portal, record 5500 (2017). doi:10.7483/OPENDATA.CMS.JKB8.RR42.

The extract `extract/events.csv` holds the 278 events of the six files, one line for each, with every column as printed and two columns in front: the final state (`4mu`, `4e` or `2e2mu`) and the year (2011 at a collision energy of 7 TeV, 2012 at 8 TeV). Energies, momenta and masses are in GeV. `extract/conditions.json` names the columns. `fetch.py` downloads the six files, checks their SHA-256 sums, checks that no event appears twice and that the mass of the four leptons rebuilt from their energies and momenta agrees with the column `M` to 0.01 GeV, and writes the extract.

The uncertainty. The files give no uncertainty for the energies and momenta. The resolution of the mass of four leptons near 125 GeV is about 1 to 2 percent in the paper of the discovery (CMS Collaboration, Physics Letters B 716, 30, 2012), and F6 Chapter 1 measures the width of the Z peak in these events. The record says that the events are a subset of the information of each event and are not suitable for a full physics analysis. About half of the data of Run 1 are public, so the excess near 125 GeV is weaker here than in the paper.

In the book: `refs/mccauley2019.yaml` and `refs/jomhari2017.yaml`.
