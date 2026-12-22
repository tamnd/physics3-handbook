"""F3, Chapter 10, fig:mtx-matvec. A matrix as a map: A x is the combination of the columns of A.

(a) The columns a1 = (2, 1) and a2 = (-1, 1) of A and the grid that they make; x = (1, 2) goes to
A x = 1 a1 + 2 a2 = (0, 3) (asserted). (b) The unit grid and x before the map.
"""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import linalg as la

A = np.array([[2, -1], [1, 1]])
X = np.array([1, 2])
assert np.array_equal(A @ X, (0, 3)) and np.array_equal(A @ X, X[0] * A[:, 0] + X[1] * A[:, 1])

ALT = ("Two panels. (a) A slanted grid made by the two arrows a1, from the origin to 2, 1, and a2, from the origin "
       "to minus 1, 1. A path goes once along a1 and then twice along a2, and an accent arrow from the origin to "
       "0, 3 marks A x, equal to a1 plus 2 a2. (b) The square grid of the unit vectors e1 and e2, with a path once "
       "along e1 and twice along e2, and an arrow x from the origin to 1, 2.")


@figure("f3-10-matvec", size=(FULL, 2.3), panels=2, alt=ALT)
def matvec(a, b):
    la.combination(a, A[:, 0], A[:, 1], 1, 2, grid=(-1, 2, -1, 3), labels=(r"\mathbf{a}_1", r"\mathbf{a}_2"),
                   name=r"\mathsf{A}\mathbf{x}")
    a.caption = r"after the map $\mathsf{A}$"
    la.combination(b, (1, 0), (0, 1), 1, 2, grid=(-1, 2, -1, 3), labels=(r"\mathbf{e}_1", r"\mathbf{e}_2"),
                   name=r"\mathbf{x}")
    b.caption = "before the map"
