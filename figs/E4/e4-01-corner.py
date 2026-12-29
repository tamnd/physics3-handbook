"""E4, Chapter 1, fig:bnd-corner. Images in a grounded corner of 90 and of 60 degrees.

Point charges in the plane z = 0, potential sum q/r (units q/(4 pi eps0) per unit length). (a) The plates are the
half-lines x = 0, y >= 0 and y = 0, x >= 0; q = +1 at (1, 1.5) and the images -1 at (-1, 1.5) and (1, -1.5), +1 at
(-1, -1.5); the rectangle of reflections is dashed. (b) The plates are the half-lines at 0 and 60 degrees; q = +1 at
r = 2, phi = 20 degrees, and five images on the circle r = 2: +1 at 140 and 260 degrees, -1 at -20, 100 and 220
degrees (the circle is dashed). Equipotentials 0.15, 0.3, 0.6 and 1.2 inside each corner. Asserted: the potential of
the charges is zero on both plates, to 1e-12, at 40 points of each.
"""

import math

import numpy as np

from _e4_01 import keep, pot
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RIGHT = [(1, 1.0, 1.5), (-1, -1.0, 1.5), (-1, 1.0, -1.5), (1, -1.0, -1.5)]


def polar(q, deg, r=2.0):
    t = math.radians(deg)
    return (q, r * math.cos(t), r * math.sin(t))


SIXTY = [polar(1, 20), polar(1, 140), polar(1, 260), polar(-1, -20), polar(-1, 100), polar(-1, 220)]

for s in np.linspace(0.05, 3.0, 40):
    assert abs(pot(RIGHT, 0.0, s)) < 1e-12 and abs(pot(RIGHT, s, 0.0)) < 1e-12
    t = math.radians(60)
    assert abs(pot(SIXTY, s, 0.0)) < 1e-12 and abs(pot(SIXTY, s * math.cos(t), s * math.sin(t))) < 1e-12

LEVELS = (0.15, 0.3, 0.6, 1.2)
BOX = (-3.0, 3.0, -3.0, 3.0)


def in_right(x, y):
    return x > 0 and y > 0


def in_sixty(x, y):
    return y > 0 and math.atan2(y, x) < math.radians(60)


def draw(c, charges, inside, plates):
    c.view(*BOX)
    for lev in LEVELS:
        for p in keep(ph.contour(lambda x, y: pot(charges, x, y), BOX, lev, n=240), inside):
            c.path(p, color="ink", width=style.VECTOR)
    for end in plates:
        c.segment((0.0, 0.0), end, color="ink", width=style.CURVE * 2)
    first = True
    for q, x, y in charges:
        if first:
            ph.charge(c, (x, y), q, r=0.17, label="q")
            first = False
        else:
            c.point((x, y), "+" if q > 0 else "-", pos="above right", hollow=True, color="muted")


ALT = ("(a) Two thick plates meet at a right angle, one along the positive horizontal axis and one along the "
       "positive vertical axis. A charge q sits inside the corner. Three open circles outside the corner mark the "
       "images, with signs minus, plus and minus, at the corners of a dashed rectangle centred on the edge. Closed "
       "and open equipotentials ring the charge inside the corner and flatten along the plates. (b) Two plates "
       "meet at 60 degrees. The charge sits between them at 20 degrees, and five open circles on a dashed circle "
       "round the edge mark the images, with signs that alternate. The equipotentials ring the charge inside the "
       "narrow corner.")


@figure("e4-01-corner", size=(FULL, 2.2), panels=2, alt=ALT)
def corner(a, b):
    draw(a, RIGHT, in_right, [(0.0, 3.0), (3.0, 0.0)])
    a.path([(1.0, 1.5), (-1.0, 1.5), (-1.0, -1.5), (1.0, -1.5)], color="muted", width=style.GRID,
           dash="dashed", closed=True)
    a.caption = "90°, three images"
    draw(b, SIXTY, in_sixty, [(3.0, 0.0), (3.0 * math.cos(math.radians(60)), 3.0 * math.sin(math.radians(60)))])
    b.circle((0.0, 0.0), 2.0, color="muted", width=style.GRID, dash="dashed")
    b.caption = "60°, five images"
