# Licence of the data

The set holds predicted solar neutrino spectra and the results of the first solar neutrino experiments.

The shapes of the spectra are tables published in papers: J. N. Bahcall, Physical Review C 56, 3391 (1997) (pp, 13N, 15O and 17F, and the gallium cross sections) and W. T. Winter et al., Physical Review C 73, 025503 (2006) (8B). They were read from the authors' LaTeX sources on arXiv (hep-ph/9710491 and nucl-ex/0406019). arXiv lists both under its assumed licence of 1991-2003 ("arXiv.org has a perpetual, non-exclusive license to distribute this article"), which gives no right to reuse. Bahcall put the same tables on his site (www.sns.ias.edu/~jnb), with no licence that could be read: on 22 December 2026 the site answered every request with 403.

The hep shape was read from PEANUTS (M. Lucente, T. Gonzalo and others), under GPL-3.0. Its README says "PEANUTS is distributed under the GPL-3.0 license, which permits the free use and modification of the software for any use." The file is a copy of Bahcall's table, so its terms are those of Bahcall's work, not those of the code. The same holds for the PEANUTS copies of the pp and 8B shapes, which the script uses only to check, and for the B16 fluxes (see ../ssm-profile/LICENSE.md).

The rates of BP00 (Bahcall, Pinsonneault and Basu 2001, astro-ph/0010346) and the predictions of Bahcall, Serenelli and Basu 2006 (astro-ph/0511337) are single numbers from papers on arXiv. The measured results in `solar-neutrino-experiments-typed.csv` and `extract/solar-neutrino-experiments.csv` were typed from the papers of the experiments. Single numbers quoted with a citation are used as facts of science.

The set uses the tables as published data of science, with their citations; the book must cite Bahcall 1997 and Winter et al. 2006 where it shows the spectra, and Vinyoles et al. 2017 for the fluxes. No licence for the tables was found. Before the book is published, the writer must confirm that printing the tables (or a figure made from them) is allowed; the papers are published by the American Physical Society.

The repository does not keep the source files. `fetch.py` downloads them into a cache and keeps the columns that the extract lists.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).
