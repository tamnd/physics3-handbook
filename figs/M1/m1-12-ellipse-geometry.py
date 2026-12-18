"""M1, Chapter 12, fig:ellipse-geometry. The parts of an elliptical orbit.

An ellipse with a = 2 and e = 0.6: the centre C, the two foci F (the attracting body) and F' at the distance c = a e
from C, the semi-major axis a, the semi-minor axis b = a sqrt(1 - e^2), the periapsis distance r_p = a (1 - e), the
apoapsis distance r_a = a (1 + e), the semi-latus rectum p = a (1 - e^2), and a point at distance r and angle theta
from F. The program checks that the sum of the distances to the two foci is 2a at that point.
"""

import math

import numpy as np
from _m1_12 import conic

from phb.figlib import FULL, figure, style

A, E = 2.0, 0.6
B = A * math.sqrt(1 - E * E)
CC = A * E
P = A * (1 - E * E)
TH = math.radians(120)
Q = P / (1 + E * math.cos(TH)) * np.array([math.cos(TH), math.sin(TH)])
assert abs(np.linalg.norm(Q) + np.linalg.norm(Q - np.array([-2 * CC, 0])) - 2 * A) < 1e-12

ALT = ("An ellipse with its long axis across. The focus F is to the right of the centre C and the other focus F' to "
       "the left. Braces and dashed lines mark the semi-major axis a, the semi-minor axis b, the distance a e from C "
       "to F, the nearest distance r_p and the farthest distance r_a, and the half-width p straight above F. A line r "
       "from F to a point on the ellipse makes the angle theta with the axis.")


@figure("m1-12-ellipse-geometry", size=(FULL, 2.7), alt=ALT)
def ellipse_geometry(c):
    c.path(conic(P, E), color="accent", width=style.CURVE)
    cx = -CC
    c.segment((-A - CC - 0.2, 0), (A - CC + 0.2, 0), color="muted", width=style.CONSTR)
    c.segment((cx, -B), (cx, B), color="muted", width=style.CONSTR, dash="dashed")
    c.point((0, 0), r=2.6)
    c.label((-0.07, 0.075), "F", pos="left", size="footnotesize")
    c.point((-2 * CC, 0), r=1.8, hollow=True)
    c.label((-2 * CC, 0), "F'", pos="below left", size="footnotesize")
    c.point((cx, 0), r=1.6)
    c.label((cx, 0), "C", pos="below left", size="footnotesize")
    c.brace((cx, B + 0.12), (cx - A, B + 0.12), label="", amplitude=3.0)
    c.label((cx - A / 2, B + 0.25), "a", pos="above", size="footnotesize")
    c.brace((cx, 0.05), (cx, B), label="")
    c.label((cx + 0.05, B / 2), "b", pos="right", size="footnotesize")
    c.brace((0, -0.08), (cx, -0.08), label="")
    c.label((cx / 2, -0.25), "ae", pos="below", size="footnotesize")
    c.segment((0, 0), (0, P), color="muted", width=style.CONSTR, dash="dashed")
    c.label((0, P * 0.6), "p", pos="right", size="footnotesize")
    c.brace((A - CC, -0.08), (0, -0.08), label="", amplitude=3.0)
    c.label(((A - CC) / 2, -0.22), "r_p", pos="below", size="footnotesize")
    c.brace((0, -B - 0.12), (-A - CC, -B - 0.12), label="", amplitude=3.0)
    c.label(((-A - CC) / 2, -B - 0.25), "r_a", pos="below", size="footnotesize")
    c.segment((0, 0), Q, width=style.VECTOR)
    c.label(Q / 2, "r", pos="above right", size="footnotesize")
    c.angle((0, 0), (1, 0), Q, label=r"\theta", r=12)
    c.point(Q, r=1.8)
