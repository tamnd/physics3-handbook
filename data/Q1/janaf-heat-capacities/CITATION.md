# How to cite the data

M. W. Chase Jr., NIST-JANAF Thermochemical Tables, 4th edition, Journal of Physical and Chemical Reference Data, Monograph 9 (1998). NIST Standard Reference Database 13, https://janaf.nist.gov. Read on 22 December 2026: table H-050 (hydrogen, ideal gas), the values at 298.15 K of the tables that `fetch.py` lists, and the tables Cu-001 and Pb-001 (solid copper and lead) up to 600 K.

The tables give the molar heat capacity at constant pressure at 1 bar (0.1 MPa). The gases are ideal gases, so that C_V = C_p - R. Below 300 K the table of hydrogen is for hydrogen in equilibrium between its ortho and para forms; the extract does not use those rows (see `data/Q1/webbook-h2`).

In the book: `refs/chase1998.yaml`. Used in Q1, Chapter 1 (equipartition in gases and the rule of Dulong and Petit) and Chapter 3 (the heat capacity of solids at low temperatures).
