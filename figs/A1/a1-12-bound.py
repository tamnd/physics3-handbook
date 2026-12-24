"""A1, Chapter 12, fig:bbg-bound. What grows and what does not: a grid of far galaxies at two times, between which the
scale factor doubles. The spacing of the grid doubles; each galaxy, and a pair of galaxies bound by their gravity,
keep their size.

A diagram, with no data. Each galaxy is an ellipse of the same size at both times; the bound pair (accent) sits at
the centre of the grid, at the same separation at both times. The program checks that the spacing doubles while the
sizes and the separation of the pair stay the same.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

S1 = 0.5                                     # the spacing of the grid at time 1; at time 2 it is 2 S1
GROWTH = 2.0
RX, RY = 0.085, 0.045                        # the half axes of a galaxy
SEP = 0.2                                    # the separation of the bound pair
X1, X2 = 0.0, 2.75                           # the centres of the two pictures
NODES = np.array([(i, j) for j in (-1, 0, 1) for i in (-1, 0, 1)], dtype=float)


def galaxy(c, p, color, tilt):
    t = np.linspace(0, 2 * math.pi, 37)
    ca, sa = math.cos(tilt), math.sin(tilt)
    x, y = RX * np.cos(t), RY * np.sin(t)
    c.path(np.stack([p[0] + ca * x - sa * y, p[1] + sa * x + ca * y], axis=1), color=color, width=style.CTRL,
           closed=True, fill=color)


def picture(c, x0, s, color_pair):
    """The grid of spacing s centred at (x0, 0), its galaxies and the pair at the centre."""
    lo, hi = -1.5 * s, 1.5 * s
    for k in (-1.5, -0.5, 0.5, 1.5):
        c.path([(x0 + k * s, lo), (x0 + k * s, hi)], color="light", width=style.GRID)
        c.path([(x0 + lo, k * s), (x0 + hi, k * s)], color="light", width=style.GRID)
    for n, (i, j) in enumerate(NODES):
        if i == 0 and j == 0:
            for d in (-SEP / 2, SEP / 2):
                galaxy(c, (x0 + d, 0.0), color_pair, 0.5)
            c.circle((x0, 0.0), SEP / 2 + RX + 0.04, color=color_pair, width=style.CONSTR, dash="dashed")
        else:
            galaxy(c, (x0 + i * s, j * s), "ink", 0.6 * n)


SPACING = [S1, GROWTH * S1]
assert SPACING[1] / SPACING[0] == GROWTH
assert SEP / 2 + RX + 0.04 < S1 / 2                    # the pair fits inside its cell at time 1
assert 2 * RX < S1 - 2 * RX                            # galaxies do not touch at time 1
assert X2 - 1.5 * SPACING[1] > X1 + 1.5 * SPACING[0] + 0.4         # the two pictures stand apart

ALT = ("Two pictures of the same square grid of nine places, at time 1 and at time 2. Between them the grid "
       "doubles in size: the distance between neighbouring places goes from one unit to two. At each place sits "
       "a small galaxy, which has the same size in both pictures. At the centre sits a pair of galaxies inside a "
       "dashed circle, bound by their gravity; the pair has the same separation in both pictures.")


@figure("a1-12-bound", size=(HALF, 1.5), aspect="auto", alt=ALT)
def bound(c):
    picture(c, X1, SPACING[0], "accent")
    picture(c, X2, SPACING[1], "accent")
    top = 1.5 * SPACING[1]
    c.text((X1, top), "time 1", pos="below", gap=0)
    c.text((X2, top + 0.02), "time 2", pos="above", gap=2)
    c.arrow((X1 + 1.5 * S1 + 0.08, 0.0), (X2 - 1.5 * SPACING[1] - 0.08, 0.0), color="ink", width=style.CTRL)
    c.text((X1, -1.5 * S1 - 0.05), "bound pair", pos="below", gap=2, color="accent")
