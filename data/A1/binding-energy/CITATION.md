# How to cite the data

The binding energies come from the Atomic Mass Evaluation 2020 (AME2020):

- W. J. Huang, M. Wang, F. G. Kondev, G. Audi and S. Naimi, "The AME 2020 atomic mass evaluation (I). Evaluation of input data, and adjustment procedures", Chinese Physics C 45, 030002 (2021), doi:10.1088/1674-1137/abddb0.
- M. Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, "The AME 2020 atomic mass evaluation (II). Tables, graphs and references", Chinese Physics C 45, 030003 (2021), doi:10.1088/1674-1137/abddaf.

The values are those of the electronic file `mass_1.mas20` of the Atomic Mass Data Center (AMDC), read on 23 December 2026 from the IAEA mirror, https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt. The same file (same SHA-256) is at the AMDC in Lanzhou, https://amdc.impcas.ac.cn/masstables/Ame2020/mass_1.mas20. Its header says that the values of the file are the unrounded version of those published in the table of paper II; the AMDC asks that any work that uses its files cite the papers, not the files (https://amdc.impcas.ac.cn/web/masseval.html).

The AMDC has since published AME 2026 (Chinese Phys. C 50, 120002 and 120003 (2026), file `mass.mas26`, listed on https://amdc.impcas.ac.cn/web/masseval.html on 23 December 2026). This set keeps AME2020, as asked; the writer may move to AME 2026.

The binding energy B of a nuclide is the energy that would be needed to take it apart into Z protons and N neutrons; AME2020 gives B/A, in keV, with its uncertainty. The table counts the atomic binding energy from the atomic masses (the masses of neutral atoms), as the AME does.

`extract/binding-energy-all.csv` has every nuclide of the table (3558 rows, A = 1 to 295). `extract/binding-energy-per-A.csv` has, for each A from 1 to 295, the nuclide with the largest B/A (295 rows; for A = 1, hydrogen-1, which ties with the neutron at 0). The columns of both are:

- `Z`, `N`, `A`, `element` (the symbol of the element; `n` for the neutron).
- `binding_energy_per_nucleon_keV`: B/A, in keV.
- `uncertainty_keV`: its uncertainty, in keV.
- `estimated`: 1 where AME2020 marks the value with `#`, which means estimated from the trends of the mass surface and not measured; 0 otherwise. 1008 of the 3558 values are estimated, and 40 of the 295 values of the per-A file, all with A of 255 or more. The file prints such a value with `#` in place of the decimal point; the extract writes the number (7111# becomes 7111).

There is no bound nuclide with A = 5 or A = 8: the per-A file gives 5He (5512.13 keV) and 8Be (7062.44 keV), which break up at once. A figure of the curve should mark them or leave them out.

Values from the table (printed by `fetch.py`; B/A in keV, with the uncertainty):

| Nuclide | B/A (keV) | uncertainty (keV) |
|---|---|---|
| 2H | 1112.2831 | 0.0002 |
| 4He | 7073.9156 | 0.0002 |
| 12C | 7680.1446 | 0.0002 |
| 16O | 7976.2072 | 0.0002 |
| 56Fe | 8790.3563 | 0.0048 |
| 58Fe | 8792.2534 | 0.0055 |
| 62Ni | 8794.5555 | 0.0069 |
| 238U | 7570.1262 | 0.0063 |

Each of these is the most bound nuclide of its A. The three most bound nuclides per nucleon are 62Ni, 58Fe and 56Fe, in that order; 56Fe is not the most bound, though it is the end point of fusion in massive stars because it is made as 56Ni.

In the book: `refs/wang2021.yaml` and `refs/huang2021.yaml`.
