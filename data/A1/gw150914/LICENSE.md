# Licence of the data

The extract holds strain data of the LIGO detectors at Hanford (H1) and Livingston (L1) around the gravitational-wave event GW150914, and the numerical relativity waveform drawn with them, from the files behind Fig. 1 of B. P. Abbott et al., Phys. Rev. Lett. 116, 061102 (2016). The files are served by the Gravitational Wave Open Science Center (GWOSC).

The event page https://gwosc.org/events/GW150914/ says "Data released under a CC BY 4.0 License", and the page https://gwosc.org/acknowledgement/ says: "Data from this web site are licensed under a Creative Commons Attribution 4.0 International License." (both checked on 23 December 2026; `fetch.py` checks the first sentence each time it runs). The licence is https://creativecommons.org/licenses/by/4.0/.

The changes made here: of the 3441 samples of each file (16384 per second) the extract keeps every 4th one, unchanged; the two observed series are put side by side in one file, and the two waveform series in another. The book draws them, and may shift and invert the H1 series as the paper does.

The paper itself is published by the American Physical Society under the Creative Commons Attribution 3.0 License (Crossref gives http://creativecommons.org/licenses/by/3.0/ for doi:10.1103/PhysRevLett.116.061102); the book quotes from it only the caption facts named in `CITATION.md`.

Credit, as GWOSC asks: "This research has made use of data or software obtained from the Gravitational Wave Open Science Center (gwosc.org), a service of the LIGO Scientific Collaboration, the Virgo Collaboration, and KAGRA." with the citation of R. Abbott et al., SoftwareX 13, 100658 (2021). `fetch.py` is under the code licence of this repository (LICENSE-CODE).
