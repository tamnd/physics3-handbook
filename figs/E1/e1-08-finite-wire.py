"""E1, Chapter 8, fig:bsv-finite-wire. The geometry of the field of a straight wire of finite length: the wire on
the y axis from y1 = -0.8 to y2 = 2.0, the point P at the distance x = 2.2, the foot O of the perpendicular, an element
dy at the angle beta from PO, at the distance r = x/cos(beta), and the angles beta1 < 0 and beta2 > 0 of the two ends.
With the current up, dB at P is into the page."""

import math

import numpy as np
from _e1_08 import current_arrow, field_in

from phb.figlib import WIDE, figure, style

X = 2.2
Y1, Y2 = -0.8, 2.0
YE = 1.05
P = np.array([X, 0.0])
B1 = math.degrees(math.atan2(Y1, X))
B2 = math.degrees(math.atan2(Y2, X))
assert B1 < 0 < B2

ALT = ("A vertical wire with an arrow up for the current, from y1 below to y2 above. A point P lies to the right of "
       "the wire at the distance x, and the foot of the perpendicular from P on the wire is O. Lines join P to both "
       "ends of the wire and to a short element dy on it. The angles beta1, beta2 and beta are marked at P from the "
       "line PO. The line from P to the element has the length r. At P a cross in a circle shows the field into the "
       "page.")


@figure("e1-08-finite-wire", size=(WIDE, 2.3), alt=ALT)
def finite(c):
    current_arrow(c, (0, Y1), (0, Y2), label="I", pos="left", at=0.25, width=style.CURVE)
    c.segment((0, YE - 0.09), (0, YE + 0.09), color="accent", width=3.0)
    c.label((0, YE), r"\mathrm{d}y", pos="left", color="accent", gap=5)
    c.label((0, Y1), "y_1", pos="left", gap=4)
    c.label((0, Y2), "y_2", pos="left", gap=4)
    c.point((0, 0), "O", pos="left")
    c.segment((0, 0), P, color="ink", width=style.CTRL, dash="dashed")
    c.label((X / 2, 0), "x", pos="below", gap=3)
    c.right_angle((0, 0), P, (0, 1))
    c.segment(P, (0, Y1), color="muted", width=style.CONSTR)
    c.segment(P, (0, Y2), color="muted", width=style.CONSTR)
    c.segment(P, (0, YE), color="ink", width=style.CTRL)
    c.label((X * 0.45, YE * 0.55), "r", pos="above right", gap=2)
    c.angle(P, (0, 0), (0, Y2), r"\beta_2", r=40)
    c.angle(P, (0, 0), (0, YE), r"\beta", r=24)
    c.angle(P, (0, Y1), (0, 0), r"\beta_1", r=30)
    field_in(c, P, r=0.11)
    c.label(P, "P", pos="below", gap=7)
    c.label(P, r"\mathrm{d}\mathbf{B}", pos="right", color="accent", gap=7)
