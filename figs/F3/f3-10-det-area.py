"""F3, Chapter 10, fig:mtx-det-area. The determinant as the factor of area, with its sign.

(a) The unit square on e1 and e2. (b) Its image under the matrix with the columns (3, 1) and (1, 2): a parallelogram
of area det = 5. (c) The columns (1, 3) and (2, 1): the area is 5 again, but A e1 to A e2 now turns clockwise, and
det = -5 (asserted). The moving figure matrix-map lets the reader drag the two columns.
"""

import numpy as np

from phb.figlib import FULL, figure

from _f3_10 import col_square

M_POS = np.array([[3, 1], [1, 2]])
M_NEG = np.array([[1, 2], [3, 1]])
assert round(np.linalg.det(M_POS)) == 5 and round(np.linalg.det(M_NEG)) == -5

ALT = ("Three panels on a light grid. (a) The unit square, shaded, with the arrows e1 along x and e2 along y. "
       "(b) A parallelogram on the arrows A e1, to the point 3, 1, and A e2, to the point 1, 2, with the caption det A "
       "equals 5. (c) A parallelogram on the arrows A e1, to the point 1, 3, and A e2, to the point 2, 1, with the caption "
       "det A equals minus 5. A small curved arrow inside the shapes of (b) and (c) shows the turn "
       "from the first arrow to the second: anticlockwise in (b), clockwise in (c).")


def turn(c, M, ccw):
    """A small curved arrow at the middle of the image of the square, from A e1 toward A e2."""
    m = (M[:, 0] + M[:, 1]) / 2
    c.arc(m, 0.22, -150, 150, color="ink", width=0.5, arrow="->" if ccw else "<-")


@figure("f3-10-det-area", size=(FULL, 2.0), panels=3, ratios=(0.6, 1.0, 1.0), alt=ALT)
def det_area(a, b, c):
    col_square(a, np.eye(2), (-0.5, 1.5, -0.5, 1.5))
    a.caption = "the unit square"
    col_square(b, M_POS, (-0.5, 4.5, -0.5, 3.5))
    turn(b, M_POS, True)
    b.caption = r"$\det\mathsf{A} = 5$"
    col_square(c, M_NEG, (-0.5, 3.5, -0.5, 4.5))
    turn(c, M_NEG, False)
    c.caption = r"$\det\mathsf{A} = -5$"
