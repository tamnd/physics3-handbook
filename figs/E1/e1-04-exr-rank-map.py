"""E1, Chapter 4, fig:pot-exr-rank-map. A computed map of the equipotentials of two charges, with four points
(exr:pot-rank-map).

+4.0 nC at (-3, 0) cm and -2.0 nC at (3, 0) cm, with k = 8.99e9 N m^2/C^2. The equipotentials are drawn every 200 V
from -1400 V to 1400 V, on a grid of 1 cm. The fields at the four points, from Coulomb's law (num2.py): A (-3, 3.5) cm
2.8e4 N/C, B (0, 0) 6.0e4 N/C, C (6.5, 3) 5.3e3 N/C, D (3, -1.2) 1.2e5 N/C, so D > B > A > C. The asserts check the
order.
"""

import math

from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CH = [(4.0e-9, (-3.0, 0.0)), (-2.0e-9, (3.0, 0.0))]      # positions in cm
BOX = (-8.0, 9.0, -5.0, 5.0)
PTS = {"A": (-3.0, 3.5), "B": (0.0, 0.0), "C": (6.5, 3.0), "D": (3.0, -1.2)}


def V(x, y):
    """The potential in volts at (x, y) in cm."""
    return sum(K * q / (0.01 * math.hypot(x - p[0], y - p[1])) for q, p in CH)


def E(x, y):
    """The size of the field in N/C, from Coulomb's law."""
    ex = ey = 0.0
    for q, p in CH:
        dx, dy = 0.01 * (x - p[0]), 0.01 * (y - p[1])
        r = math.hypot(dx, dy)
        ex += K * q * dx / r**3
        ey += K * q * dy / r**3
    return math.hypot(ex, ey)


SIZES = {n: E(*p) for n, p in PTS.items()}
assert SIZES["D"] > SIZES["B"] > SIZES["A"] > SIZES["C"]
assert abs(SIZES["B"] - 5.99e4) < 100 and abs(V(0, 0) - 599) < 1
LEVELS = [200.0 * k for k in range(-7, 8)]

ALT = ("A map with a grid of 1 cm squares. A positive charge sits at minus 3 cm and a negative charge at plus 3 cm on "
       "the x axis. Dashed equipotentials every 200 volts are close circles round each charge and wider curves "
       "between and beyond. Four points are marked: A above the positive charge, B midway between the charges, C to "
       "the upper right far from both, and D just below the negative charge. The equipotential V = 0 is drawn darker "
       "and labelled 0 V: a large circle round the negative charge.")


@figure("e1-04-exr-rank-map", size=(FULL, 3.1), alt=ALT)
def rank_map(c):
    c.view(*BOX)
    for x in range(-8, 10):
        c.segment((x, BOX[2]), (x, BOX[3]), color="muted", width=0.2)
    for y in range(-5, 6):
        c.segment((BOX[0], y), (BOX[1], y), color="muted", width=0.2)
    for lev in LEVELS:
        for pts in ph.contour(V, BOX, lev, n=240):
            c.path(pts, color="ink" if lev == 0 else "muted", width=style.CTRL, dash="dashed")
    ph.charge(c, CH[0][1], 1.0, r=0.3)
    ph.charge(c, CH[1][1], -1.0, r=0.3)
    for n, p in PTS.items():
        c.point(p, color="ink", r=2.0)
        c.label(p, n, pos="above right", gap=2, halo=True)
    c.text((-8.0, BOX[2]), "grid of 1 cm", pos="below right", gap=3, color="mutedtext")
    # V = 0 on the circle 4/r1 = 2/r2 round -q: centre (5, 0), radius 4; the label sits at its top
    c.label((5.0, 4.0), r"0\ \mathrm{V}", pos="above", size="footnotesize", halo=True)
