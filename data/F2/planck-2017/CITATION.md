# How to cite the data

D. B. Newell, F. Cabiati, J. Fischer, K. Fujii, S. G. Karshenboim, H. S. Margolis, E. de Mirandés, P. J. Mohr, F. Nez, K. Pachucki, T. J. Quinn, B. N. Taylor, M. Wang, B. M. Wood and Z. Zhang, "The CODATA 2017 values of h, e, k, and N_A for the revision of the SI", Metrologia 55, L13-L16 (2018). doi:10.1088/1681-7575/aa950a.

The extract is the part of Table 1 of the paper that fixes the Planck constant: four values of h from Kibble balances (NIST-15, NRC-17, NIST-17 and LNE-17) and four values of the Avogadro constant N_A by the X-ray crystal density method (IAC-11, IAC-15, IAC-17 and NMIJ-17). The values were typed from the table; `fetch.py` holds them and writes the extract.

The uncertainty. Each value has its standard uncertainty in the concise form of the table, as 6.626 070 133(60) × 10^-34 J s, and the table prints its relative standard uncertainty. A value of N_A gives h = (N_A h) / N_A, with the same relative uncertainty. `fetch.py` takes for N_A h the product of the exact values of h and N_A of 2019, which differs from the CODATA 2014 value by 4.7 parts in 10^10. In its adjustment CODATA multiplied the uncertainties of these eight data by 1.7, to make them consistent; the extract gives the uncertainties as the paper prints them, before that factor.

In the book: `refs/newell2018.yaml`. F2 uses the data in Chapter 1 (the values of h that fixed the SI) and in Chapter 8 (their weighted mean and the Birge ratio).
