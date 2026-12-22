"""F3, Chapter 10, fig:mtx-det-zero. A matrix with the determinant zero.

(a) The columns (2, 4) and (1, 2) are parallel, so the unit square (grey) goes onto the segment from (0, 0) to
(3, 6) of the line y = 2x (accent). (b) The system 2x + y = 3, 4x + 2y = 5 of this matrix: the lines y = 3 - 2x and
y = 2.5 - 2x are parallel, and the system has no answer (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style

M = np.array([[2, 1], [4, 2]])
assert np.linalg.det(M) == 0 and np.linalg.matrix_rank(np.column_stack([M, (3, 5)])) == 2

ALT = ("Two panels. (a) A grey unit square at the origin, and the arrows A e1, to the point 2, 4, and A e2, to "
       "the point 1, 2, both along one line through the origin. The image of the square is a thick accent "
       "segment of the line y equals 2 x, from the origin to the point 3, 6. (b) Two parallel falling lines, "
       "2 x plus y equals 3 and 4 x plus 2 y equals 5, that never meet.")


@figure("f3-10-det-zero", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def det_zero(a, b):
    a.axes(-0.4, 3.4, -0.4, 6.4, xticks=(1, 2, 3), yticks=(2, 4, 6), over=0.3)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", k=0.8, edge="muted", width=style.CTRL)
    a.path([(0, 0), (3, 6)], color="accent", width=style.CURVE + 2.0)
    a.arrow((0, 0), M[:, 0], label=r"\mathsf{A}\mathbf{e}_1", pos="right")
    a.arrow((0, 0), M[:, 1], label=r"\mathsf{A}\mathbf{e}_2", pos="right")
    a.label((3, 6), "y = 2x", pos="right")
    a.caption = "the square goes onto a line"

    b.axes(-0.4, 2.4, -1.4, 3.4, xticks=(1, 2), yticks=(-1, 1, 2, 3), over=0.3)
    b.view(-0.6, 2.8, -1.6, 3.8)
    b.path([(x, 3 - 2 * x) for x in (0.05, 1.95)], color="ink", width=style.CURVE)
    b.path([(x, 2.5 - 2 * x) for x in (0.05, 1.7)], color="muted", width=style.CURVE)
    b.label((0.1, 3.1), "2x + y = 3", pos="right")
    b.label((1.7, 2.5 - 3.4), "4x + 2y = 5", pos="below")
    b.caption = "no answer"
