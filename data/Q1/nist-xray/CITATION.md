# How to cite the data

R. D. Deslattes, E. G. Kessler Jr., P. Indelicato, L. de Billy, E. Lindroth, J. Anton, J. S. Coursey, D. J. Schwab, C. Chang, R. Sukumar, K. Olsen and R. A. Dragoset, X-ray Transition Energies (version 1.2), National Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/XrayTrans. Read on 22 December 2026: the transitions KL2, KL3, KM3, L3M5 and the K edge of the elements from neon to uranium, energies in electronvolts.

The database is described in R. D. Deslattes, E. G. Kessler Jr., P. Indelicato, L. de Billy, E. Lindroth and J. Anton, "X-ray transition energies: new approach to a comprehensive evaluation", Reviews of Modern Physics 75, 35-99 (2003), doi:10.1103/RevModPhys.75.35.

The column `exp_eV` is a direct measurement where one exists. A value with the flag `*` is interpolated from nearby elements, and a value with the flag `#` differs much from the theory. Use `theory_eV` where `exp_eV` is empty.

In the book: `refs/deslattes2003.yaml`. Used in Q1, Chapter 5 (the K lines, the K edge and the law of Moseley).
