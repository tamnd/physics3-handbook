"""F3, Chapter 10, fig:mtx-rotation-cube. Two turns of a cube in the two orders.

The unit cube with a corner at the origin (grey edges). (a) R_x(30 deg) R_z(40 deg) times each corner: first the
turn about z, then about x. (b) R_z(40 deg) R_x(30 deg): the other order. The two images differ, and each of the 12
edges keeps the length 1 in both (asserted). The moving figure rotation lets the reader set the two angles.
"""

import numpy as np
from _f3_10 import CUBE, CUBE_EDGES, CUBE_FACES, rot_x, rot_z

from phb.figlib import FULL, figure, style

M1 = rot_x(30) @ rot_z(40)
M2 = rot_z(40) @ rot_x(30)
assert not np.allclose(M1, M2)
for M in (M1, M2):
    assert np.allclose(M.T @ M, np.eye(3)) and abs(np.linalg.det(M) - 1) < 1e-12
    for i, j in CUBE_EDGES:
        assert abs(np.linalg.norm(M @ CUBE[i] - M @ CUBE[j]) - 1) < 1e-12

ALT = ("Two drawings in space, each with the axes x, y and z and a grey wire cube of side 1 with one corner at the "
       "origin. (a) A solid cube in the accent colour, the grey cube turned first by 40 degrees about z and then "
       "by 30 degrees about x. (b) The grey cube turned by the same two turns in the other order, first about x "
       "and then about z. The accent cubes in the two drawings point in different directions.")


def cube(c, M, caption):
    c.axes3(length=(1.9, 1.9, 1.7))
    for i, j in CUBE_EDGES:
        c.segment3(CUBE[i], CUBE[j], color="muted", width=style.CONSTR, dash="dashed")
    P = CUBE @ M.T
    for f in CUBE_FACES:
        c.polygon3(P[list(f)], fill="accent", k=0.78, opacity=0.85, edge="accent", width=style.VECTOR)
    c.caption = caption


@figure("f3-10-rotation-cube", size=(FULL, 2.5), panels=2, view=(-50, 20), alt=ALT)
def rotation_cube(a, b):
    cube(a, M1, r"$\mathsf{R}_x\mathsf{R}_z$: first $z$, then $x$")
    cube(b, M2, r"$\mathsf{R}_z\mathsf{R}_x$: first $x$, then $z$")
