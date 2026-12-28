# How to cite the data

H. M. Pickett, R. L. Poynter, E. A. Cohen, M. L. Delitsky, J. C. Pearson and H. S. P. Müller, "Submillimeter, millimeter, and microwave spectral line catalog", Journal of Quantitative Spectroscopy and Radiative Transfer 60, 883 (1998), doi:10.1016/S0022-4073(98)00091-0. The catalog itself is at https://spec.jpl.nasa.gov.

`co.csv` gives the first 15 lines of carbon monoxide from `c028001.cat`: the quantum number of the upper level, the frequency and its error in MHz, and the energy of the lower level in 1/cm. In the catalog a negative number of the molecule marks a frequency that was measured; the others come from a fit. The best frequencies of the first lines were measured by G. Winnewisser, S. P. Belov, T. Klaus and R. Schieder, Journal of Molecular Spectroscopy 184, 468 (1997).

`others.csv` gives the first lines of HCN (`c027001.cat`) and CS (`c044001.cat`). The lines of HCN are groups of close lines, and the file has the mean of each group, weighted with the strengths.

In the book: `refs/pickett1998.yaml`. Used in Q2, Chapter 7 (the opening, an exercise, and the lab).
