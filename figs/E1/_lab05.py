"""E1, Chapter 5: the simulated readings of the lab lab:cap-epsilon0, as printed in the table of
07-cap-epsilon0-lab.md: the number N of sheets in each spacer, the gap d = N t with t = 0.100 mm, A/d with
A = 0.0400 m^2, the reading C and its error dC (from 0.05 mm in the gap and 1 pF in the reading)."""

import numpy as np

N = np.array([10, 15, 20, 30, 40])
D_MM = N * 0.100
A = 0.0400
X = A / (D_MM * 1e-3)                                  # A/d in m: 40.0, 26.7, 20.0, 13.3, 10.0
C_PF = np.array([371.0, 251.0, 198.0, 142.0, 108.0])
DC_PF = np.array([17.6, 7.8, 4.6, 2.3, 1.5])
