"""F4, Chapter 9, fig:lgd-multipoles. The monopole, the dipole and the quadrupole, made of charges on the axis.

Units: k q = 1, in a plane through the axis (vertical), the box -2 to 2. (a) q at the origin; (b) q at z = 0.25 and -q
at z = -0.25 (the moment 0.5); (c) q at z = +-0.5 and -2q at the origin (the moment Q2 = 2 q d^2 = 0.5). The
equipotentials by marching squares (physics.contour, 200 x 200), positive levels solid and negative dashed: (a) 0.6,
0.9, 1.5, 3; (b) +-0.15, +-0.3, +-0.6, +-1.2; (c) +-0.08, +-0.16, +-0.32, +-0.64, so that every loop closes inside
the box (the widest cross the axis at 1.84 and 1.90, asserted). At r = 1.8 on the axis the exact
potential is above the leading term by under 5 % for the dipole (0.5/r^2) and under 10 % for the quadrupole
(0.5/r^3), asserted.
The charges are drawn by physics.charge, with no names (the caption gives them).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-2.0, 2.0, -2.0, 2.0)
SETS = (
    ([(0.0, 0.0, 1.0)], (0.6, 0.9, 1.5, 3.0), ["q"]),
    ([(0.0, 0.25, 1.0), (0.0, -0.25, -1.0)], (-1.2, -0.6, -0.3, -0.15, 0.15, 0.3, 0.6, 1.2), ["q", "-q"]),
    ([(0.0, 0.5, 1.0), (0.0, 0.0, -2.0), (0.0, -0.5, 1.0)], (-0.64, -0.32, -0.16, -0.08, 0.08, 0.16, 0.32, 0.64),
     ["q", "-2q", "q"]),
)


def potential(charges):
    def v(x, y):
        return sum(q / max(math.hypot(x - a, y - b), 1e-9) for a, b, q in charges)
    return v


R = 1.8
assert 1 < potential(SETS[1][0])(0, R) / (0.5 / R ** 2) < 1.05
assert 1 < potential(SETS[2][0])(0, R) / (2 * 0.25 / R ** 3) < 1.1
assert abs(potential(SETS[1][0])(0, 1.843) - 0.15) < 1e-3 and abs(potential(SETS[2][0])(0, 1.9) - 0.08) < 2e-3
LINES = [{lev: ph.contour(potential(ch), BOX, lev, 200) for lev in levels} for ch, levels, _ in SETS]

ALT = ("Three panels of equipotentials in a plane through a vertical axis, solid for positive values and dashed for "
       "negative ones. (a) One positive charge: circles round it. (b) A positive charge above a negative one: solid "
       "loops round the upper charge and dashed loops round the lower one, mirror images, split by the horizontal "
       "line through the middle. (c) Positive charges above and below a double negative charge in the middle: solid "
       "loops cap the top and the bottom, and dashed loops lie round the middle and spread out sideways toward the "
       "equator.")


def draw(c, k):
    charges, levels, _ = SETS[k]
    for lev in levels:
        for p in LINES[k][lev]:
            c.path(p, color="ink", width=style.CTRL, dash="solid" if lev > 0 else "dashed")
    c.view(*BOX)
    for a, b, q in charges:
        ph.charge(c, (a, b), q, r=0.13)


@figure("f4-09-multipoles", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def multipoles(a, b, c):
    for k, (cv, cap) in enumerate(zip((a, b, c), ("monopole", "dipole", "quadrupole"))):
        draw(cv, k)
        cv.caption = cap
