"""F3, Chapter 10, fig:mtx-rotation-square. A turn by 30 degrees keeps lengths.

(a) The square of side 2 with a corner at the origin (grey), and its image under R(30 deg) (accent), with the
diagonals; each side and diagonal keeps its length (asserted). (b) v = (3.0, 4.0) and R v = (0.598, 4.964), both of
length 5, on a dashed circle of radius 5.
"""

import numpy as np
from _f3_10 import rot

from phb.figlib import FULL, figure, style

R = rot(30)
SQ = np.array([[0, 0], [2, 0], [2, 2], [0, 2]], float)
IMG = SQ @ R.T
V = np.array([3.0, 4.0])
RV = R @ V
assert np.allclose(RV, (0.598, 4.964), atol=5e-4) and abs(np.linalg.norm(RV) - 5) < 1e-12
for i in range(4):
    for j in range(i + 1, 4):
        assert abs(np.linalg.norm(IMG[i] - IMG[j]) - np.linalg.norm(SQ[i] - SQ[j])) < 1e-12

ALT = ("Two panels. (a) A grey square of side 2 with one corner at the origin and its two diagonals, and the same "
       "square turned by 30 degrees anticlockwise about the origin, in the accent colour, with its diagonals. An "
       "angle mark of 30 degrees sits at the origin between the bottom side and its image. (b) An arrow v from the "
       "origin to the point 3, 4 and its image R v, turned by 30 degrees, to the point 0.598, 4.964. Both tips lie "
       "on a dashed circle of radius 5.")


@figure("f3-10-rotation-square", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rotation_square(a, b):
    a.axes(-1.4, 2.6, -0.4, 2.9, xticks=(-1, 1, 2), yticks=(1, 2), over=0.3)
    for pts, color, k in ((SQ, "muted", 0.85), (IMG, "accent", 0.8)):
        a.region(pts, color=color, k=k, edge=color, width=style.CURVE)
        a.path([pts[0], pts[2]], color=color, width=style.CTRL)
        a.path([pts[1], pts[3]], color=color, width=style.CTRL)
    a.angle((0, 0), SQ[1], IMG[1], r"30^\circ", r=26)
    a.caption = "a square"

    b.axes(-0.6, 3.6, -0.4, 5.4, xticks=(1, 2, 3), yticks=(1, 2, 3, 4, 5), over=0.3)
    b.arc((0, 0), 5.0, 40, 110, color="muted", width=style.CTRL, dash="dashed")
    b.arrow((0, 0), V, label=r"\mathbf{v}", pos="right")
    b.arrow((0, 0), RV, color="accent", width=style.CURVE, label=r"\mathsf{R}\mathbf{v}", pos="above right")
    b.angle((0, 0), V, RV, r"30^\circ", r=30)
    b.caption = "a vector"
