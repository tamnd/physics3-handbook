"""E1, Chapter 4, fig:pot-saddle. The potential V = a(x^2 - y^2) near the centre of four charges (ex:pot-saddle).

a = 200 V/m^2, x and y in metres over [-0.3, 0.3]. The equipotentials are drawn at V = 0, +-2, +-5, +-9, +-14 V
(hyperbolas, and the two lines y = +-x for V = 0), and the arrows of E = -grad V = (-2ax, 2ay) on a grid. The point
(0.10, 0.20) m has E = (-40, 80) V/m, of size 89 V/m, drawn in ink.
"""

import math

import numpy as np
from _e1_04 import arrow_grid

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A = 200.0
L = 0.3
BOX = (-L, L, -L, L)


def V(x, y):
    return A * (x * x - y * y)


def E(x, y):
    return np.array([-2 * A * x, 2 * A * y])


P = (0.10, 0.20)
assert np.allclose(E(*P), (-40, 80)) and abs(math.hypot(*E(*P)) - 89.4) < 0.1
LEVELS = [0.0, 2.0, -2.0, 5.0, -5.0, 9.0, -9.0, 14.0, -14.0]
SC = 0.06 / 80                                    # metres of drawing per V/m

ALT = ("A square map near the centre of four charges, with a positive charge off each side on the x axis and a "
       "negative charge off the top and the bottom. The dashed equipotentials are hyperbolas, opening left and right "
       "and up and down, with two crossing straight lines for zero potential. Arrows of the field point toward the "
       "centre along x and away from it along y. A dot marks the point 0.10, 0.20 metres with its field arrow.")


@figure("e1-04-saddle", size=(WIDE, 2.9), alt=ALT)
def saddle(c):
    c.view(-L - 0.07, L + 0.07, -L - 0.07, L + 0.07)
    for lev in LEVELS:
        for pts in ph.contour(V, BOX, lev, n=120):
            c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    xs = np.arange(-0.2, 0.21, 0.1)                # P is a node of the grid; its arrow is drawn in ink
    arrow_grid(c, E, xs, xs, scale=SC, cap=0.085, skip=lambda x, y: math.hypot(x - P[0], y - P[1]) < 0.01)
    c.path([(-L, -L), (L, -L), (L, L), (-L, L)], color="ink", width=style.AXIS, closed=True)
    for k in (-0.2, 0.2):                         # no 0 labels: the charges sit there
        c.tick((k, -L), (0, 1))
        c.label((k, -L), f"{k:.1f}", pos="below", tick=True)
        c.tick((-L, k), (1, 0))
        c.label((-L, k), f"{k:.1f}", pos="left", tick=True)
    c.label((L, -L), r"x\ (\mathrm{m})", pos="below right", gap=8)
    c.label((-L, L), r"y\ (\mathrm{m})", pos="above left")
    for p, q in (((L + 0.04, 0), 1.0), ((-L - 0.04, 0), 1.0), ((0, L + 0.04), -1.0), ((0, -L - 0.04), -1.0)):
        ph.charge(c, p, q, r=0.025)
    e = E(*P)
    c.point(P, color="ink", r=2.0)
    c.arrow(P, (P[0] + SC * e[0], P[1] + SC * e[1]), color="ink", width=style.VECTOR)
    c.label(P, r"89\ \mathrm{V/m}", pos="below", halo=True)
