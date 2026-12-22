"""E3, Chapter 2, fig:rfr-depth (eq:rfr-apparent-depth). A ray from P at the depth d = 3 units leaves the water at
x = 1.4 units, so theta_2 = 25.0 and theta_1 = 34.3 degrees (n = 1.333). Drawn back it meets the vertical through P at
P', at d' = x/tan(theta_1) = 2.05 units. The angles are larger than for a ray to an eye straight above.
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, mark, ray, snell, water
from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 3.0
X = 1.4
TH2 = math.degrees(math.atan2(X, D))
TH1 = snell(TH2, N_WATER, 1.0)
DI = X / math.tan(math.radians(TH1))
assert abs(TH2 - 25.0) < 0.05 and abs(TH1 - 34.3) < 0.05 and abs(DI - 2.05) < 0.01

P = np.array([0.0, -D])
PI = np.array([0.0, -DI])
Q = np.array([X, 0.0])
OUT = Q + 2.0 * np.array([math.sin(math.radians(TH1)), math.cos(math.radians(TH1))])

ALT = ("A point P on the bottom of a pool, at the depth d. A ray goes up from P at a slant, reaches the surface at the "
       "horizontal distance x to the right of the point above P, and bends away from the normal into the air. The "
       "angle in the water is theta 2 and the angle in the air, larger, is theta 1. A dashed line continues the ray "
       "in the air back under the water. It meets the vertical through P at P', above P, at the depth d prime.")


@figure("e3-02-depth", size=(W(0.75), 2.8), alt=ALT)
def depth(c):
    c.view(-2.2, 3.4, -3.7, 1.9)
    water(c, -2.0, 3.2, -D, 0.0)
    c.segment((-2.0, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
    ph.ground(c, -2.0, 3.2, -D)
    c.segment((0.0, 1.6), P, color="muted", width=style.CONSTR, dash="dotted")
    c.segment(Q + (0, 1.6), Q - (0, 1.4), color="muted", width=style.CTRL, dash="dashed")
    ray(c, P, Q, width=style.VECTOR)
    ray(c, Q, OUT, width=style.VECTOR)
    c.segment(Q, PI, color="muted", width=style.CTRL, dash="dashed")
    mark(c, Q, Q - (0, 1), P, r"\theta_2", r=26)
    mark(c, Q, Q + (0, 1), OUT, r"\theta_1", r=22)
    c.point(P, "P", pos="below right")
    c.point(PI, "P'", pos="right", hollow=True)
    ph.dimension(c, (0.0, 0.0), P, "d", offset=-0.9)
    ph.dimension(c, (0.0, 0.0), PI, "d'", offset=-0.4)
    ph.dimension(c, (0.0, 0.0), Q, "x", offset=0.35)
    c.text((3.2, 0.0), "air", pos="above left")
    c.text((3.2, 0.0), "water", pos="below left")
