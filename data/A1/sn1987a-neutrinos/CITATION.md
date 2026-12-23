# How to cite the data

The neutrino events of supernova SN 1987A in the Large Magellanic Cloud, seen on 23 February 1987 by the water Cherenkov detectors Kamiokande II (Japan) and IMB (Irvine-Michigan-Brookhaven, USA). The measurements are those of the two collaborations:

- K. Hirata, T. Kajita, M. Koshiba et al., "Observation of a neutrino burst from the supernova SN1987A", Physical Review Letters 58, 1490-1493 (1987), doi:10.1103/PhysRevLett.58.1490.
- K. S. Hirata et al., "Observation in the Kamiokande-II detector of the neutrino burst from supernova SN1987A", Physical Review D 38, 448-458 (1988), doi:10.1103/PhysRevD.38.448.
- R. M. Bionta, G. Blewitt, C. B. Bratton et al., "Observation of a neutrino burst in coincidence with supernova 1987A in the Large Magellanic Cloud", Physical Review Letters 58, 1494-1496 (1987), doi:10.1103/PhysRevLett.58.1494.
- C. B. Bratton et al., "Angular distribution of events from SN1987A", Physical Review D 37, 3361-3363 (1988), doi:10.1103/PhysRevD.37.3361.

The PDFs of these papers could not be read on 23 December 2026 (the publisher refused the automatic request). `fetch.py` takes the tables from the LaTeX sources of two later papers that print them, and checks that the two copies agree for every time, energy and energy error:

- D. F. G. Fiorillo, M. Heinlein, H.-T. Janka, G. Raffelt, E. Vitagliano and R. Bollig, "Supernova simulations confront SN 1987A neutrinos", Physical Review D 108, 083040 (2023), doi:10.1103/PhysRevD.108.083040, arXiv:2308.01403 (version 2). Its two tables "SN 1987A neutrinos in Kamiokande II" (from Hirata et al. 1988) and "SN 1987A neutrinos in IMB" (from Bratton et al. 1988) give all the columns of the extract.
- T. J. Loredo and D. Q. Lamb, "Bayesian analysis of neutrinos observed from supernova SN 1987A", Physical Review D 65, 063002 (2002), doi:10.1103/PhysRevD.65.063002, arXiv:astro-ph/0107260 (version 1). Its Table I gives the times and energies, with the energy errors.

The DOIs were checked on Crossref. The abstract of Hirata et al. (1987) gives 11 electron events of 7.5 to 36 MeV in an interval of 13 s from 7:35:35 UT (to within 1 minute); the extract agrees (events 1 to 5 and 7 to 12, 7.5 to 35.4 MeV, the last at 12.439 s).

Times: each detector has its own zero, its first event. The first Kamiokande II event was at 7:35:35 UT, but the clock of Kamiokande II was uncertain by about 1 minute; the first IMB event was at 7:35:41.374 UT to within 50 ms. So the two lists cannot be lined up to better than a minute from the clocks alone, and the plot puts the first event of each detector at t = 0.

`extract/sn1987a-neutrinos.csv` has one row per event; the first line is a comment (#). The columns:

- `detector`: Kamiokande II or IMB.
- `event`: the event number of the tables.
- `t_s`: time after the first event of the same detector, in seconds.
- `nhit`: the number of photomultipliers hit (empty for Kamiokande II events 13 to 16).
- `energy_mev`, `energy_err`: energy of the detected positron or electron and its error, in MeV. The neutrino energy is higher, by about 1.3 MeV for the capture of an antineutrino on a proton.
- `angle_deg`, `angle_err`: the angle of the track to the direction pointing away from the Large Magellanic Cloud, in degrees. Hirata et al. (1987) give 15 +/- 27 degrees for Kamiokande II event 2; the 1988 paper, copied here, gives 40 +/- 27.
- `background`: 1 for the Kamiokande II events 6 and 13 to 16, which are usually attributed to background (event 6 has fewer hits than the threshold of the analysis), else 0. Events 13 to 16 come from Loredo and Lamb (2002), and their energy errors are a fit of theirs.

Without the background events: Kamiokande II has 11 events in 12.439 s with 7.5 to 35.4 MeV, IMB 8 events in 5.582 s with 19 to 39 MeV, 19 events in all. The Baksan detector saw 5 more events, not in the extract.

In the book: `refs/hirata1987.yaml`, `refs/bionta1987.yaml`, `refs/fiorillo2023.yaml` and `refs/loredo2002.yaml` (BibTeX entries for these, and for `hirata1988` and `bratton1988`, are proposed with this data set).
