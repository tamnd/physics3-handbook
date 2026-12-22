"""F3, Chapter 10, fig:mtx-det-volume. The determinant of a 3 by 3 matrix as a volume.

The unit cube (grey, dashed) and the box with slanted sides on the columns (2, 0, 0), (0.6, 1.5, 0) and
(0.4, 0.5, 1.2) (accent). The matrix is upper triangular, so det = 2 x 1.5 x 1.2 = 3.6 (asserted).
"""

import numpy as np
from _f3_10 import CUBE, CUBE_EDGES, CUBE_FACES

from phb.figlib import WIDE, figure, style

A = np.array([[2, 0.6, 0.4], [0, 1.5, 0.5], [0, 0, 1.2]])
assert abs(np.linalg.det(A) - 3.6) < 1e-12

ALT = ("A drawing in space with the axes x, y and z. A grey dashed unit cube sits at the origin. Around it, a "
       "larger box with slanted sides in the accent colour stands on three arrows from the origin: a1 along x, 2 "
       "long; a2 in the floor, leaning toward x; and a3 up, leaning toward x and y. The box is marked with its "
       "volume, det A equals 3.6.")


@figure("f3-10-det-volume", size=(WIDE, 2.4), view=(-60, 20), alt=ALT)
def det_volume(c):
    c.axes3(length=(3.0, 2.4, 1.9))
    for i, j in CUBE_EDGES:
        c.segment3(CUBE[i], CUBE[j], color="muted", width=style.CONSTR, dash="dashed")
    P = CUBE @ A.T
    for f in CUBE_FACES:
        c.polygon3(P[list(f)], fill="accent", k=0.85, opacity=0.75, edge="accent", width=style.VECTOR)
    for k in range(3):
        c.arrow3((0, 0, 0), A[:, k], color="ink", width=style.CURVE, label=rf"\mathbf{{a}}_{k + 1}",
                 pos=("below", "below right", "left")[k])
    c.label(P.mean(axis=0) + (0, 0, 0.95), r"\det\mathsf{A} = 3.6", pos="above")
