# How to cite the data

The strain of the LIGO detector at Hanford (H1) for the 4096 s around the gravitational-wave event GW150914, the file `H-H1_GWOSC_4KHZ_R1-1126257415-4096.txt.gz` of the event GW150914 of GWTC-1, version 3, at https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/, served by the Gravitational Wave Open Science Center. `fetch.py` downloaded it on 28 December 2026 (164 479 356 bytes) and checks its SHA-256. GWOSC asks users to cite one of its data papers, for these data:

- R. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Open data from the first and second observing runs of Advanced LIGO and Advanced Virgo", SoftwareX 13, 100658 (2021), doi:10.1016/j.softx.2021.100658.

The event itself:

- B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Observation of Gravitational Waves from a Binary Black Hole Merger", Physical Review Letters 116, 061102 (2016), doi:10.1103/PhysRevLett.116.061102.

The file starts at GPS time 1126257415 and holds 4096 samples a second; the event is at GPS time 1126259462.4, 2047.4 s into the file. The event page of the catalogue gives a network matched-filter signal-to-noise ratio of 25.2.

The files:

- `extract/hist.csv`: columns `lo`, `hi`, `count`: the number of samples of z, the whitened strain in units of its robust standard deviation, in bins of 0.25 from -12 to 12. The 96 bins hold all 16 711 680 samples of the 4080 s kept.
- `extract/seconds.csv`: columns `second`, `gps`, `max_abs_z`: for each second from 8 to 4087 after the start of the file, the largest |z| in it.
- `extract/conditions.json`: the source, the steps, the standard deviation and the kurtosis of z, the largest |z| and its GPS time, and the counts of |z| at least 1, 2, ..., 8 with what a Gaussian expects.

The uncertainty. The counts are exact for the steps of `fetch.py`, and they depend on those steps: another band or another estimate of the spectrum gives other counts. GWOSC publishes data-quality flags beside the strain; the extract does not use them, so the glitch 261 s after the event is kept.

In the book: `refs/abbott2021.yaml` and `refs/abbott2016.yaml`.
