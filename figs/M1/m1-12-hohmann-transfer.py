"""M1, Chapter 12, fig:hohmann-transfer. The Hohmann transfer from a circle of radius r1 to a circle of radius r2.

Drawn for r2 = 2.5 r1, in units of r1, with the centre of force at the origin and the motion counterclockwise. The
transfer ellipse has its periapsis P at (r1, 0) and its apoapsis A at (-r2, 0), so a_t = (r1 + r2) / 2 and
e_t = (r2 - r1) / (r2 + r1). The two burns are along the motion: up at P, down at A. Their arrows are drawn to the
scale of the speeds, 3 units for the circular speed at r1; the program computes them with hohmann() and checks
them against the vis-viva equation (GM = 1).
"""

import math

import numpy as np
from _m1_12 import conic, hohmann

from phb.figlib import figure, style

R1, R2 = 1.0, 2.5
D1, D2, TF = hohmann(R1, R2)
AT = (R1 + R2) / 2
assert abs(D1 - (math.sqrt(2 / R1 - 1 / AT) - math.sqrt(1 / R1))) < 1e-12
assert abs(D2 - (math.sqrt(1 / R2) - math.sqrt(2 / R2 - 1 / AT))) < 1e-12
ET = (R2 - R1) / (R2 + R1)
PT = AT * (1 - ET * ET)
K = 3.0                     # the arrows show K times the burns, in units of the circular speed at r1

ALT = ("A dot at the centre with two circles around it, a small one and one two and a half times as large. A "
       "coloured half ellipse goes from the point P on the right of the small circle, over the top, to the point A "
       "on the left of the large circle; the other half of the ellipse is dashed. A short arrow at P points up, along "
       "the motion, and a shorter arrow at A points down, also along the motion.")


@figure("m1-12-hohmann-transfer", size=(3.2, 2.9), alt=ALT)
def hohmann_transfer(c):
    c.view(-2.75, 2.75, -2.65, 2.75)
    c.circle((0, 0), R1, color="ink", width=style.VECTOR)
    c.circle((0, 0), R2, color="ink", width=style.VECTOR)
    c.path(conic(PT, ET, 0, math.pi), color="accent", width=style.CURVE)
    c.path(conic(PT, ET, math.pi, 2 * math.pi), color="accent", width=style.CTRL, dash="dashed")
    c.point((0, 0), r=2.4)
    c.segment((0, 0), (R1 * math.cos(math.radians(-60)), R1 * math.sin(math.radians(-60))), color="muted",
              width=style.CONSTR)
    c.label((0.5 * math.cos(math.radians(-60)), 0.5 * math.sin(math.radians(-60))), "r_1", pos="right")
    c.segment((0, 0), (R2 * math.cos(math.radians(-120)), R2 * math.sin(math.radians(-120))), color="muted",
              width=style.CONSTR)
    c.label((1.6 * math.cos(math.radians(-120)), 1.6 * math.sin(math.radians(-120))), "r_2", pos="left")
    c.arrow((R1, 0), (R1, K * D1), color="ink", width=style.CURVE, label=r"\Delta v_1", pos="right")
    c.arrow((-R2, 0), (-R2, -K * D2), color="ink", width=style.CURVE, label=r"\Delta v_2", pos="left")
    c.point((R1, 0), "P", pos="below right")
    c.point((-R2, 0), "A", pos="above left")
