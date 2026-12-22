"""F3, Chapter 10, fig:mtx-misc-det. A small determinant does not mean a fragile system.

(a) The map 0.1 I shrinks the unit square to a square of the side 0.1: the determinant is 0.01, and the condition
number is 1 (asserted). (b) The matrix of eq:mtx-near-parallel, with the columns (1, 1) and (1, 1.01), sends the
unit square to a thin parallelogram of the same area 0.01, with the condition number 402 (asserted). Both panels
have the same scale, and the grey square is the unit square.
"""

import numpy as np

from phb.figlib import FULL, figure, style

SMALL = 0.1 * np.eye(2)
THIN = np.array([[1.0, 1.0], [1.0, 1.01]])
assert abs(np.linalg.det(SMALL) - 0.01) < 1e-12 and abs(np.linalg.det(THIN) - 0.01) < 1e-12
assert abs(np.linalg.cond(SMALL) - 1) < 1e-12 and round(np.linalg.cond(THIN)) == 402

ALT = ("Two panels on the same light grid, from 0 to 2.2. Each shows the unit square in grey. (a) A tiny square of "
       "the side 0.1 at the origin, in the accent colour, the image under 0.1 times the identity. Its caption "
       "says that the determinant is 0.01 and the condition number is 1. (b) A long, thin parallelogram in the "
       "accent colour from the origin to the point 2, 2.01, the image under the matrix with the columns 1, 1 and "
       "1, 1.01. It looks like a line. Its caption says that the determinant is 0.01 and the condition number "
       "is 402.")


def image(c, M, tag):
    c.grid(0, 2.2, 0, 2.2)
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", k=0.85, edge="muted", width=style.CTRL)
    a, b = M[:, 0], M[:, 1]
    c.region([(0, 0), a, a + b, b], color="accent", k=0.5, edge="accent", width=style.CURVE)
    c.label((1.1, 1.75), tag, pos="center", size="small", gap=0)


@figure("f3-10-misc-det", size=(FULL, 1.7), panels=2, alt=ALT)
def misc_det(a, b):
    image(a, SMALL, r"0.1\,\mathsf{I}")
    a.caption = r"$\det = 0.01$, $\kappa = 1$"
    image(b, THIN, r"\begin{pmatrix} 1 & 1 \\ 1 & 1.01 \end{pmatrix}")
    b.caption = r"$\det = 0.01$, $\kappa = 402$"
