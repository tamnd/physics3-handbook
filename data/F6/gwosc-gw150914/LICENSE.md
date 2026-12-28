# Licence of the data

The extract is made from one file of strain data of the LIGO detector at Hanford (H1) around the gravitational-wave event GW150914, served by the Gravitational Wave Open Science Center (GWOSC) for the catalogue GWTC-1, version 3.

The pages of gwosc.org end with "Data released under a CC BY 4.0 License" (read on 26 December 2026), and the page https://gwosc.org/acknowledgement/ says: "Data from this web site are licensed under a Creative Commons Attribution 4.0 International License." The licence is https://creativecommons.org/licenses/by/4.0/.

The changes made here: the strain is whitened, kept from 20 to 1000 Hz, cut by 8 s at each end and put in units of its robust standard deviation, as `fetch.py` describes. The extract keeps only counts: the samples in bins of 0.25 standard deviations (`extract/hist.csv`), the largest size in each second (`extract/seconds.csv`), and the counts beyond 1 to 8 standard deviations (`extract/conditions.json`). The source file (164 MB) is not in the repository: `fetch.py` keeps its SHA-256 sum as it was read on 28 December 2026 and downloads it again.

Credit, as GWOSC asks: "This research has made use of data or software obtained from the Gravitational Wave Open Science Center (gwosc.org), a service of the LIGO Scientific Collaboration, the Virgo Collaboration, and KAGRA." with the citation of R. Abbott et al., SoftwareX 13, 100658 (2021).

The files of `extract/` are under the licence of the book (LICENSE), with the credit above. `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE).
