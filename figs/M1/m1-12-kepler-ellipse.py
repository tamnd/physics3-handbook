"""M1, Chapter 12, fig:kepler-ellipse. Kepler's second law: equal areas in equal times.

An orbit with e = 0.6 (a = 1) and three sectors swept by the radius from the focus in the same time, one tenth of
the period each: near the periapsis (short and wide), on the side, and near the apoapsis (long and thin). Dots mark
the positions at every twentieth of the period. The program computes the sectors from Kepler's equation and checks
that their areas are equal to 0.1 pi a b within 0.5 %.
"""

import math

import numpy as np
from _m1_12 import ellipse, position, sector

from phb.figlib import FULL, figure, style

A, E = 1.0, 0.6
B = A * math.sqrt(1 - E * E)
SECTORS = [(-0.05, 0.05), (0.2, 0.3), (0.45, 0.55)]


def area(poly):
    x, y = np.asarray(poly).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


for f0, f1 in SECTORS:
    assert abs(area(sector(A, E, f0, f1, 400)) / (0.1 * math.pi * A * B) - 1) < 0.005

ALT = ("An ellipse with the attracting body at the right-hand focus. Three shaded slices start at the focus: a short "
       "wide one at the near end, one on the upper side, and a long thin one at the far end. Each slice is swept in "
       "the same time and has the same area. Dots on the ellipse at equal steps of time are far apart near the focus "
       "and close together at the far end.")


@figure("m1-12-kepler-ellipse", size=(FULL, 2.4), alt=ALT)
def equal_areas(c):
    for f0, f1 in SECTORS:
        c.region(sector(A, E, f0, f1), color="accent", k=0.65, edge="accent")
    c.path(ellipse(A, E), color="accent", width=style.CURVE)
    for k in range(20):
        c.point(position(A, E, k / 20), r=1.5)
    c.point((0, 0), r=2.8)
    c.label((0, 0), "F", pos="below left", size="footnotesize", gap=3)
    c.label(position(A, E, 0.0) * 0.55, r"A_1", pos="center", size="footnotesize")
    c.label(position(A, E, 0.25) * 0.6, r"A_2", pos="center", size="footnotesize")
    c.label(position(A, E, 0.5) * 0.6, r"A_3", pos="center", size="footnotesize")
    c.text((0.25, -0.62), "fast near the focus", pos="below", size="scriptsize")
    c.text((-1.45, -0.62), "slow far away", pos="below", size="scriptsize")
