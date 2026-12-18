"""M1, Chapter 12, fig:exr-circle-through-centre. An orbit that is a circle through the centre of force.

The circle of radius R with its centre C at (R, 0) passes through the centre of force O. A point P of the circle at
the angle theta has r = OP = 2R cos(theta): the angle OPD is a right angle, D the far end of the diameter through O
(@exr:circle-through-centre). The program checks r against the distance OP.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

R, TH = 1.0, math.radians(35)
C, D = np.array([R, 0.0]), np.array([2 * R, 0.0])
P = C + R * np.array([math.cos(2 * TH), math.sin(2 * TH)])
assert abs(np.hypot(*P) - 2 * R * math.cos(TH)) < 1e-12 and abs(math.atan2(P[1], P[0]) - TH) < 1e-12

ALT = ("A circle that passes through the point O on its left. Its centre C and the far point D lie on the diameter "
       "through O. A body P on the upper part of the circle is joined to O by a line of length r, at the angle theta "
       "to the diameter; the line from P to D meets OP at a right angle.")


@figure("m1-12-exr-circle-through-centre", size=(HALF, 2.0), alt=ALT)
def circle_through_centre(c):
    c.circle(C, R, color="accent", width=style.CURVE)
    c.segment((0, 0), D, color="muted", width=style.CTRL, dash="dashed")
    c.segment(P, D, color="muted", width=style.CONSTR, dash="dotted")
    c.right_angle(P, (0, 0), D)
    c.segment((0, 0), P, width=style.VECTOR)
    c.label(P / 2, "r", pos="above left")
    c.angle((0, 0), D, P, label=r"\theta", r=16)
    c.point((0, 0), r=2.6)
    c.label((0, 0), "O", pos="left")
    c.point(C, r=1.6, hollow=True)
    c.label(C, "C", pos="below")
    c.point(D, r=1.6)
    c.label(D, "D", pos="right")
    c.point(P, r=2.2)
    c.label(P, "P", pos="above right")
    c.label((1.5 * R, 0), "R", pos="below")
