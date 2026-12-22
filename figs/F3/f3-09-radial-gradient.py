"""F3, Chapter 9, fig:crv-radial-gradient. The levels of U = -k/r and the force -grad U on one ray.

A plane through the centre, in units where k = 1. The circles r = 1/(2/3 + n/3) for n = 0 to 4, that is r = 1.5, 1,
0.75, 0.6 and 0.5, are the levels U = -2/3, -1, -4/3, -5/3 and -2 at equal steps of 1/3 (asserted). On the ray at
25 degrees the force -grad U = -(k/r^2) r-hat of eq:crv-gradient-radial is drawn at r = 0.9, 1.3 and 1.9, at the scale
0.45 per unit: the lengths 0.556, 0.266 and 0.125, in the ratio 1/r^2 (asserted).
"""

import numpy as np
from _f3_09 import polar, rhat

from phb.figlib import WIDE, figure, style

LEVELS = [1 / (2 / 3 + n / 3) for n in range(5)]
assert np.allclose(np.diff([-1 / r for r in LEVELS]), -1 / 3)
RS, K, P = (0.9, 1.3, 1.9), 0.45, 25.0
LEN = [K / r ** 2 for r in RS]
assert [round(x, 3) for x in LEN] == [0.556, 0.266, 0.125]

ALT = ("A dot at the centre and five circles round it, the levels of the potential energy at equal steps. The "
       "circles crowd together near the centre: the gap between neighbours is widest outside and narrowest inside. "
       "On one ray from the centre three arrows point back toward the centre, the force minus grad U. The arrow "
       "nearest the centre is the longest, and the arrow farthest out is the shortest.")


@figure("f3-09-radial-gradient", size=(WIDE, 2.6), alt=ALT)
def radial_gradient(c):
    c.view(-1.9, 2.3, -1.6, 1.6)
    for r in LEVELS:
        c.circle((0, 0), r, color="muted", width=style.CTRL)
    c.point((0, 0), r=1.8)
    c.segment((0, 0), polar(2.15, P), color="muted", width=style.CONSTR, dash="dashed")
    for r, L in zip(RS, LEN):
        q = polar(r, P)
        c.point(q, r=1.3)
        c.arrow(q, q - L * rhat(P), color="accent", width=style.CURVE)
    c.label(polar(1.9, P) - LEN[2] * rhat(P), "-\\nabla U", pos="below right", color="accent", gap=3)
    c.label(polar(2.15, P), "r", pos="right", gap=2)
