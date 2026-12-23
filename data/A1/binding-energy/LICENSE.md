# Licence of the data

The values come from the AME2020 tables of the Atomic Mass Data Center (AMDC), published as two open-access papers in Chinese Physics C 45 (2021), 030002 and 030003. Both papers are under the Creative Commons Attribution 3.0 licence (CC BY 3.0, https://creativecommons.org/licenses/by/3.0/): the page of paper II on the journal site (https://cpc.ihep.ac.cn/article/doi/10.1088/1674-1137/abddaf) gives it as `dc.rights` and says that for content "published under the terms of the Creative Commons Attribution 3.0 license" users "don't need to request permission to copy, distribute and display the final published version of the article"; Crossref gives the same licence for both papers. Read on 23 December 2026.

The electronic file `mass_1.mas20` itself states no licence. Its header says its values are the unrounded version of the published table, and the AMDC page https://amdc.impcas.ac.cn/web/masseval.html says: "Any work that will use these files should make reference to the original papers listed above, and not to the electronic files." The main IAEA page of the AMDC mirror (https://www-nds.iaea.org/amdc/) could not be read (it answered with a browser check), so its terms of use, if any, were not seen.

So the set uses the published AME2020 values under CC BY 3.0 of the papers, with the citations of Wang et al. 2021 and Huang et al. 2021. The numbers are also facts of science. The writer may want to confirm that the CC BY 3.0 of the papers covers the electronic table; the AMDC asks only for the citation.

The repository does not keep the source file. `fetch.py` downloads it into a cache and keeps the columns that the extract lists.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).
