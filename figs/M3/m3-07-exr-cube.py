"""M3, Chapter 7, fig:rgd-exr-cube (exr:rgd-cube). A cube of side a = 1 drawn in space from the near lower corner O,
with the axes x, y and z along the three edges that meet there, and the body diagonal from O to the far corner
(1, 1, 1) dashed, since it runs inside the cube."""

import numpy as np

import _m3_07 as k
from phb.figlib import HALF, figure, style

ALT = ("A cube drawn in space with its near lower corner O. Three arrows x, y and z run from O along the three edges "
       "that meet there and on past the cube. A dashed line runs from O through the inside of the cube to the far "
       "upper corner. One edge is marked a.")


@figure("m3-07-exr-cube", size=(HALF, 2.4), view=(-120, 22), alt=ALT)
def cube(c):
    for pts, n in k.faces((0, 0, 0), (1, 1, 1)):
        if k.visible(c, n):
            c.polygon3(pts, fill="ink", k=0.9 - 0.08 * int(np.argmax(np.abs(n))), opacity=1.0, edge=None)
    lo, hi = np.zeros(3), np.ones(3)
    for i in range(3):
        for a in (0, 1):
            for b in (0, 1):
                p, q = lo.copy(), lo.copy()
                j, m = [x for x in range(3) if x != i]
                p[j] = q[j] = a
                p[m] = q[m] = b
                q[i] = 1
                normals = [np.eye(3)[j] * (1 if a else -1), np.eye(3)[m] * (1 if b else -1)]
                seen = any(k.visible(c, nn) for nn in normals)
                c.path(c.P(np.array([p, q])), color="ink", width=style.CTRL, dash="solid" if seen else "dashed")
    c.path(c.P(np.array([lo, hi])), color="accent", width=style.VECTOR, dash="dashed")
    c.point(c.P(hi), r=1.4, color="accent")
    for i, name in enumerate(("x", "y", "z")):
        e = np.eye(3)[i]
        ln = 1.75 if i == 2 else 1.45      # z reaches past the top face, which lies behind it
        c.path(c.P(np.array([e, ln * e])), color="ink", width=style.AXIS, arrow="->")
        c.label(c.P(ln * e), name, pos="auto", gap=2)
    c.point(c.P(lo), r=1.4)
    c.label(c.P(lo), "O", pos="below", gap=3)
    c.label(c.P((0.5, 0, 0)), "a", pos="below", gap=3)
