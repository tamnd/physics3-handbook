# How to cite the data

The first gravitational wave seen, GW150914, as recorded by the two LIGO detectors on 14 September 2015, from the files behind Fig. 1 of

- B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Observation of Gravitational Waves from a Binary Black Hole Merger", Physical Review Letters 116, 061102 (2016), doi:10.1103/PhysRevLett.116.061102, arXiv:1602.03837.

served by the Gravitational Wave Open Science Center, event page https://gwosc.org/events/GW150914/, files https://gwosc.org/GW150914data/P150914/fig1-observed-H.txt, fig1-observed-L.txt, fig1-waveform-H.txt and fig1-waveform-L.txt. `fetch.py` downloaded them on 23 December 2026 and checks their SHA-256. GWOSC asks users to cite one of its data papers, for these data:

- R. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Open data from the first and second observing runs of Advanced LIGO and Advanced Virgo", SoftwareX 13, 100658 (2021), doi:10.1016/j.softx.2021.100658.

The DOIs were checked on Crossref.

From the caption of Fig. 1, as printed on the event page: times are relative to 14 September 2015 at 09:50:45 UTC; all series are filtered with a 35-350 Hz band-pass filter and with band-reject filters at strong instrumental lines; "GW150914 arrived first at L1 and 6.9 (+0.5 -0.4) ms later at H1; for a visual comparison the H1 data are also shown, shifted in time by this amount and inverted (to account for the detectors' relative orientations)". The waveform is "a numerical relativity waveform for a system with parameters consistent with those recovered from GW150914".

The files:

- `extract/gw150914-observed.csv`: columns `t_s` (time in seconds after 09:50:45 UTC), `h1_strain_e21` and `l1_strain_e21` (the filtered strain of H1 and L1 in units of 1e-21). Every 4th sample of the GWOSC files, from 0.25 s to 0.459 s, 4096 samples per second.
- `extract/gw150914-waveform.csv`: columns `t_h1_s`, `h1_strain_e21`, `t_l1_s`, `l1_strain_e21`: the numerical relativity waveform projected on each detector and filtered in the same way, on its own time grid, every 4th sample.

Each file starts with a comment line (#). The largest |strain| is 1.13e-21 in the H1 series (at 0.402 s) and 1.03e-21 in the L1 series (at 0.419 s); the waveform peaks at 1.24e-21 (H1) and 1.02e-21 (L1) near 0.42 s (`fetch.py` prints these).

The source parameters on the event page (median and 90 percent range, from the later paper B. P. Abbott et al., "Binary Black Hole Mergers in the First Advanced LIGO Observing Run", Physical Review X 6, 041015 (2016), doi:10.1103/PhysRevX.6.041015): black holes of 36.2 (+5.2 -3.8) and 29.1 (+3.7 -4.4) solar masses merged into one of 62.3 (+3.7 -3.1) solar masses, radiating 3.0 +/- 0.5 solar masses of energy, at a distance of 420 (+150 -180) Mpc.

In the book: `refs/abbott2016.yaml` and `refs/abbott2021.yaml` (BibTeX entries for both are proposed with this data set).
