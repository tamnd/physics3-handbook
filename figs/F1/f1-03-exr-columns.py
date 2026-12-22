"""F1, Chapter 3, fig:dim-exr-columns. The columns of four quantities A, B, C and D as exponents of L, M and T, for
exr:dim-columns: A a density (-3, 1, 0), B an angular momentum (2, 1, -1), C a pressure (-1, 1, -2) and D a momentum
(1, 1, -1). The figure gives only the letters; the exercise asks for the names.
"""

from phb.figlib import WIDE, figure

from _f1_03 import colbars

COLS = {"A": (-3, 1, 0), "B": (2, 1, -1), "C": (-1, 1, -2), "D": (1, 1, -1)}

ALT = ("Four groups of three bars in a row, marked A, B, C and D, with the letters L, M and T under the bars and the "
       "exponent on each bar. A: minus 3, 1, 0. B: 2, 1, minus 1. C: minus 1, 1, minus 2. D: 1, 1, minus 1.")


@figure("f1-03-exr-columns", size=(WIDE, 1.6), alt=ALT)
def exr_columns(c):
    for i, (k, col) in enumerate(COLS.items()):
        colbars(c, 0.5 + i * 1.05, 0.0, col, k, math_name=True)
