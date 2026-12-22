"""F4, Chapter 3, fig:ftr-fraunhofer. The waves from two strips of a screen towards a far point.

A plane wave (wave fronts, arrow) falls from the left on a screen at X = 0 with an opening from -0.9 to 0.9. Two
parallel rays leave the heights 0 and x = 0.7 at the angle theta = 25 degrees. The foot F of the perpendicular from
the point at x onto the ray from 0 lies at the distance x sin(theta) along that ray (asserted), so the path from x is
shorter by x sin(theta); the right triangle 0, F, x is shaded, with the right angle at F (asserted). The angle theta
is marked at x, against a dashed line square to the screen, so that the label x sin(theta) under the ray from 0 is
clear of lines. The rays are 1.8 long and end inside the view, and the label of the far point stands to their right.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

TH = math.radians(25.0)
U = np.array([math.cos(TH), math.sin(TH)])
P0, PX = np.array([0.0, 0.0]), np.array([0.0, 0.7])
F = float(PX @ U) * U
assert abs(np.linalg.norm(F - P0) - 0.7 * math.sin(TH)) < 1e-12
assert abs((PX - F) @ U) < 1e-12

ALT = ("A sketch. Wave fronts with an arrow come from the left to a screen, drawn as a vertical line with an "
       "opening. From two points of the opening, marked 0 and x, two parallel rays leave up and to the right at the "
       "angle theta towards a far point. A short shaded right triangle between the two rays shows the extra length "
       "x sin theta of the path from 0.")


@figure("f4-03-fraunhofer", size=(WIDE, 1.9), alt=ALT)
def fraunhofer(c):
    c.view(-1.6, 3.2, -1.25, 1.55)
    for X in (-1.3, -1.0, -0.7):
        c.path([(X, -0.85), (X, 0.85)], color="muted", width=style.CTRL)
    c.arrow((-1.45, -1.05), (-0.55, -1.05), color="ink", width=style.CTRL)
    c.text((-1.0, 1.1), "plane wave")
    c.path([(0.0, -1.2), (0.0, -0.9)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.9), (0.0, 1.2)], color="ink", width=style.CURVE)
    c.text((0.0, 1.4), "screen")
    c.region([tuple(P0), tuple(F), tuple(PX)], color="accent", k=0.8, edge=None)
    t = 1.8
    for p in (P0, PX):
        c.arrow(tuple(p), tuple(p + t * U), color="accent", width=style.CURVE)
    c.path([tuple(PX), tuple(F)], color="ink", width=style.CTRL, dash="dashed")
    c.right_angle(tuple(F), tuple(P0), tuple(PX), s=4.5)
    c.path([tuple(PX), (1.2, 0.7)], color="muted", width=style.CONSTR, dash="dashed")
    c.angle(tuple(PX), (1.0, 0.7), tuple(PX + U), "\\theta", r=30.0)
    c.point(tuple(P0), "0", pos="left")
    c.point(tuple(PX), "x", pos="left")
    c.label(tuple((P0 + F) / 2), "x\\sin\\theta", pos="below right")
    assert max(p[1] + t * U[1] for p in (P0, PX)) < 1.5
    c.text((2.45, 1.1), "to the far point")
