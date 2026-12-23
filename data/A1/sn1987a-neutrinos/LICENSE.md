# Licence of the data

The extract holds measured numbers (arrival times, energies, angles and numbers of hit photomultipliers of 24 neutrino events) first published by the Kamiokande II and IMB collaborations:

- K. Hirata et al., Phys. Rev. Lett. 58, 1490 (1987), doi:10.1103/PhysRevLett.58.1490, and K. S. Hirata et al., Phys. Rev. D 38, 448 (1988), doi:10.1103/PhysRevD.38.448 (Kamiokande II);
- R. M. Bionta et al., Phys. Rev. Lett. 58, 1494 (1987), doi:10.1103/PhysRevLett.58.1494, and C. B. Bratton et al., Phys. Rev. D 37, 3361 (1988), doi:10.1103/PhysRevD.37.3361 (IMB).

`fetch.py` reads them from the copies of the tables in two later papers, from their LaTeX sources on arXiv:

- D. F. G. Fiorillo et al., Phys. Rev. D 108, 083040 (2023), arXiv:2308.01403v2;
- T. J. Loredo and D. Q. Lamb, Phys. Rev. D 65, 063002 (2002), arXiv:astro-ph/0107260v1.

All six papers are published by the American Physical Society; Crossref gives for the four that `fetch.py` names by DOI the licence page http://link.aps.org/licenses/aps-default-license, the usual copyright of the publisher. None of them is open access under a Creative Commons licence. The two arXiv e-prints carry the arXiv.org perpetual, non-exclusive license to distribute (https://arxiv.org/licenses/nonexclusive-distrib/1.0/), which grants rights to arXiv only.

No licence lets anyone reuse these papers beyond the facts of science they report. The book uses only those facts, the measured values of the events, with a citation to the papers. The repository does not keep the arXiv sources; `fetch.py` downloads them into a cache, checks their SHA-256 and reads only the two tables. Cite the data as in `CITATION.md`. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
