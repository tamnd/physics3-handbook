"""F3, Chapter 6, fig:dvc-eddy. The currents round the eddy of ex:dvc-eddy, at 36.3333 N and 62.3333 W.

The OSCAR grid of data/F3/ocean-currents, 3 points on each side of the centre, drawn in kilometres with the steps
Delta x = 29.859 km and Delta y = 37.065 km of the latitude of the centre (asserted). The four neighbours of the
stencil have v_E = 0.4374 and v_W = -0.6325 m/s to the north, and u_N = -0.4692 and u_S = 0.6535 m/s to the east,
and eq:dvc-central gives zeta = 3.306e-5 1/s (asserted). The dashed loop, a rectangle in kilometres, goes through
the eight nearest points; the circulation round it by the trapezoid rule is 1.441e5 m^2/s, which over its area
4.427e9 m^2 gives 3.256e-5 1/s (asserted).
"""

import math

import numpy as np
from _f3_06 import EDDY, oscar

from phb.figlib import WIDE, figure, style

LAT, LON, U, V, DXS, DY, ZETA, DIV = oscar()
J = int(np.argmin(abs(LAT - EDDY[0])))
I = int(np.argmin(abs(LON - EDDY[1])))
DX = float(DXS[J])
assert abs(DX - 29859) < 1 and abs(DY - 37065) < 1
assert abs(V[J, I + 1] - 0.4374) < 1e-9 and abs(V[J, I - 1] + 0.6325) < 1e-9
assert abs(U[J + 1, I] + 0.4692) < 1e-9 and abs(U[J - 1, I] - 0.6535) < 1e-9
assert abs(ZETA[J, I] - 3.306e-5) < 0.0005e-5


def circulation():
    """Round the rectangle through the eight nearest points, counterclockwise, by the trapezoid rule on each side."""
    ring = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]
    g = 0.0
    for (i0, j0), (i1, j1) in zip(ring[:-1], ring[1:]):
        dx, dy = (i1 - i0) * DX, (j1 - j0) * DY
        u = (U[J + j0, I + i0] + U[J + j1, I + i1]) / 2
        v = (V[J + j0, I + i0] + V[J + j1, I + i1]) / 2
        g += u * dx + v * dy
    return g


GAM = circulation()
AREA = 4 * DX * DY
assert abs(GAM - 1.441e5) < 0.0005e5 and abs(AREA - 4.427e9) < 0.0005e9 and abs(GAM / AREA - 3.256e-5) < 0.0005e-5

ALT = ("A square patch of the ocean grid, seven points by seven, with an arrow of the current at each point. The "
       "arrows go round the centre counterclockwise: north on the east side, west on the north side, south on the "
       "west side and east on the south side. The four neighbours of the centre, marked E, W, N and S, are drawn as "
       "larger dots, and a dashed rectangle goes through the eight points nearest the centre. A scale shows 30 "
       "kilometres and an arrow of 0.5 metres per second.")


@figure("f3-06-eddy", size=(WIDE, 2.9), alt=ALT)
def eddy(c):
    dx, dy = DX / 1e3, DY / 1e3
    k = 24.0                                     # km of arrow per m/s
    c.view(-3.6 * dx, 3.6 * dx + 12, -3.5 * dy - 14, 3.5 * dy)
    for j in range(-3, 4):
        for i in range(-3, 4):
            u, v = U[J + j, I + i], V[J + j, I + i]
            p = np.array([i * dx, j * dy])
            c.point(p, r=0.9, color="muted")
            if not np.isnan(u):
                c.arrow(p, p + k * np.array([u, v]), color="ink", width=style.VECTOR)
    sq = [(-dx, -dy), (dx, -dy), (dx, dy), (-dx, dy)]
    c.path(sq, color="accent", width=style.VECTOR, closed=True, dash="dashed")
    c.point((0, 0), r=1.8, hollow=True)
    for name, (i, j), pos in (("E", (1, 0), "below right"), ("W", (-1, 0), "above left"),
                              ("N", (0, 1), "above right"), ("S", (0, -1), "below left")):
        c.point((i * dx, j * dy), r=2.0, color="accent")
        c.label((i * dx, j * dy), name, pos=pos, gap=4, halo=True)
    y0 = -3.5 * dy - 8
    c.path([(-3 * dx, y0), (-2 * dx, y0)], color="ink", width=style.VECTOR)
    c.tick((-3 * dx, y0), (0, 1))
    c.tick((-2 * dx, y0), (0, 1))
    c.text((-2.5 * dx, y0), "30 km", pos="below", size="small")
    c.arrow((1.2 * dx, y0), (1.2 * dx + 0.5 * k, y0), color="ink", width=style.VECTOR)
    c.text((1.2 * dx + 0.5 * k, y0), "0.5 m/s", pos="right", size="small")
