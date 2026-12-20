"""E1, Chapter 3, exr:gau-edge-charge. A point charge q at the middle of one edge of a cube. Four such cubes round
the edge (three drawn dashed) enclose the charge. The flux through the cube, summed numerically over its four faces
that do not touch the charge, is q/(4 eps0) (assert); the two faces that contain the edge have no flux, because the
field runs along them."""

import math

import numpy as np
from _e1_03 import box_edges

from phb.figlib import FULL, figure, style

QP = np.array([0.0, 0.0, 0.5])


def face_flux(axis, x0, sign, n=600):
    """The flux / (q/eps0) through the unit square face {axis = x0} of the cube 0..1, outward normal sign."""
    s = (np.arange(n) + 0.5) / n
    u, v = np.meshgrid(s, s)
    p = [None, None, None]
    others = [i for i in range(3) if i != axis]
    p[axis], p[others[0]], p[others[1]] = np.full_like(u, x0), u, v
    d = [p[i] - QP[i] for i in range(3)]
    r = np.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2)
    return float((sign * d[axis] / (4 * math.pi * r**3)).sum() / n**2)


TOTAL = face_flux(0, 1.0, 1) + face_flux(1, 1.0, 1) + face_flux(2, 0.0, -1) + face_flux(2, 1.0, 1)
assert abs(TOTAL - 0.25) < 1e-3

ALT = ("A cube drawn with solid edges and a positive charge q at the middle of its left front vertical edge. "
       "Three more cubes, drawn with thin grey edges, share that edge, so that four cubes surround the charge.")


@figure("e1-03-exr-edge-charge", size=(FULL * 0.55, 2.4), view=(-58, 22), alt=ALT)
def edge(c):
    for lo, hi in (((-1, 0, 0), (0, 1, 1)), ((0, -1, 0), (1, 0, 1)), ((-1, -1, 0), (0, 0, 1))):
        box_edges(c, lo, hi, color="muted", width=style.CONSTR)
    for f in ([(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
              [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]):
        c.polygon3(f, fill="accent", k=0.85, opacity=0.6, edge=None)
    box_edges(c, (0, 0, 0), (1, 1, 1))
    c.point(tuple(QP), color="accent", r=3.2)
    c.label(tuple(QP), "+", pos="center", color="white", gap=0)
    c.label(tuple(QP), "q", pos="above right", gap=6, halo=True)
