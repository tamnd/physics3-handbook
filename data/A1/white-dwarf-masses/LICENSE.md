# Licence of the data

The extract holds measured numbers (masses, radii and effective temperatures with their errors) copied from four papers. `fetch.py` reads them from the LaTeX sources of the papers on arXiv. No licence lets anyone reuse these papers beyond the facts of science they report. The book uses only those facts, with a citation to each paper.

The arXiv e-prints:

- arXiv:1703.10625v1 (Sirius B, Bond et al. 2017, ApJ 840, 70),
- arXiv:1709.00478v1 (40 Eridani B, Bond, Bergeron and Bédard 2017, ApJ 848, 16),
- arXiv:1510.00485v1 (Procyon B, Bond et al. 2015, ApJ 813, 106),
- arXiv:1706.05016v1 (Parsons et al. 2017, MNRAS 470, 4473).

All four carry the arXiv.org perpetual, non-exclusive license to distribute (https://arxiv.org/licenses/nonexclusive-distrib/1.0/). That licence grants rights to arXiv only. It gives the reader no right to copy, change or pass on the text, the tables or the source files.

The published papers:

- The three ApJ papers are published by IOP Publishing for the American Astronomical Society. Crossref gives for each the licence page https://iopscience.iop.org/page/copyright, which is the usual copyright of the publisher. They are not open access.
- The MNRAS paper is published by Oxford University Press for the Royal Astronomical Society. Crossref gives no licence for it; it falls under the usual copyright of the publisher.

None of these grants reuse rights beyond the facts.

The eclipsing binaries of Parsons et al. (2017) are not in VizieR: on 22 December 2026 neither the CDS server nor the CfA mirror had a catalogue J/MNRAS/470/4473. So the terms of the CDS do not apply, and Table 2 of the paper is read from the arXiv source instead.

The repository does not keep the arXiv sources. `fetch.py` downloads them into a cache, checks their SHA-256 and reads only the numbers it needs. The extract `extract/white-dwarfs.csv` is a list of facts from the papers above; cite them as in `CITATION.md`. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
