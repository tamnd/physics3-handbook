# Licence of the data

The set holds numbers of the B16-GS98 standard solar model of N. Vinyoles, A. M. Serenelli and others (ApJ 835, 202, 2017). The authors put the model files on A. Serenelli's page (http://www.ice.cat/personal/aldos/Solar_Data.html, later at www.ice.csic.es). The paper asks users to take the data from there, and gives no licence for it. On 22 December 2026 the page could not be reached, so its terms were not seen.

The files were read from two copies in public code repositories:

- SolarAxionFlux (S. Hoof and L. Thormaehlen), whose code is under the BSD 3-clause licence. Its README says that it re-distributes "adjusted solar models" and asks users to cite the paper of each model (for B16, arXiv:1611.09867). The BSD licence of the code does not change the terms of the model data, which belong to the authors of the model.
- PEANUTS (M. Lucente, T. Gonzalo and others), under GPL-3.0. Its README says "PEANUTS is distributed under the GPL-3.0 license, which permits the free use and modification of the software for any use." The model files in its Data folder are copies of the B16 files, so the same applies: the terms of the data are those of the model's authors.

The numbers checked against the paper come from its LaTeX source on arXiv (1611.09867v4). The paper is on arXiv under arXiv's non-exclusive licence to distribute ("I grant arXiv.org a perpetual, non-exclusive license to distribute this article."), which gives no right to reuse. The energies per neutrino (alpha) and mean neutrino energies are from Bahcall 2002 (PRC 65, 025801), on arXiv under arXiv's assumed licence of 1991-2003, which also gives no right to reuse. Single numbers quoted with a citation are used as facts of science.

The set uses the model as published data of science, with its citation; the book must cite Vinyoles et al. 2017 where it uses the numbers. No licence for the data was found. Before the book is published, the writer must confirm the terms with the authors (A. Serenelli, ICE-CSIC).

The repository does not keep the source files. `fetch.py` downloads them into a cache and keeps the columns that the extract lists.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).
