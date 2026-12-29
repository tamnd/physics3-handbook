# How to cite the data

H. E. Ives and G. R. Stilwell, "An Experimental Study of the Rate of a Moving Atomic Clock", *Journal of the Optical Society of America* **28**, 215-226 (1938), doi:10.1364/JOSA.28.000215.

The values are typed from a secondary source, Table I of C. Wang, "Study on data analysis for Ives-Stilwell-type experiments based on first principles", arXiv:2212.13107v16 (2026), https://arxiv.org/abs/2212.13107v16, accessed 29 December 2026, which takes them from Tables I and III of the paper of 1938.

In the book: `refs/ives1938.yaml`.

- `extract/ives-stilwell-1938.csv` holds the eight lines of H-beta, one row each: the case and plate number, the ion that gave the atoms (H2 for H2+, H3 for H3+), the speed beta, the first-order shift beta lambda_0 computed from the voltage, the first-order shift observed, the shift of the mean computed as 0.5 beta^2 lambda_0, and the shift of the mean observed, all in angstrom, with lambda_0 = 4861 angstrom.

Note on row 3 (plate 163): the numbers are given as the table prints them, but they do not agree. With beta lambda_0 = 15.30 angstrom, 0.5 beta^2 lambda_0 is 0.0241 angstrom, not the printed 0.0238. Wang notes this below his Table I and puts it down to the rounding of beta lambda_0 to two decimals in the paper of 1938. The figure `fig:dop-ives` plots the row at 15.30 and 0.0225 against the curve 0.5 beta^2 lambda_0 and does not use the printed 0.0238.

Transcribed for Physics 3.0, volume R1, chapter 10, and checked by `fetch.py`.
