"""M1, Chapter 12, fig:ellipse-string. An ellipse drawn with a string and two pins, and the semi-minor axis from it.

The ellipse of fig:ellipse-geometry, a = 2 and e = 0.6, with the focus F at the origin and the other focus F' at
(-2ae, 0). (a) The string from F' to a point Q of the ellipse and on to F: the two distances r' and r add up to 2a at
each point. (b) At the end B of the minor axis the two distances are equal, so each is a; the centre C, the focus F
and B make a right triangle with the sides c = ae, b and a, so b^2 + c^2 = a^2 and b = a sqrt(1 - e^2). The program
checks r + r' = 2a at the points of the ellipse, |BF| = |BF'| = a and b = a sqrt(1 - e^2) = 1.6.
"""

import math

import numpy as np
from _m1_12 import conic

from phb.figlib import FULL, figure, style

A, E = 2.0, 0.6
CC = A * E                         # the distance c from the centre to a focus
P = A * (1 - E * E)
B = A * math.sqrt(1 - E * E)
F, F2, C = np.array([0.0, 0.0]), np.array([-2 * CC, 0.0]), np.array([-CC, 0.0])
TOP = np.array([-CC, B])           # the end B of the minor axis
TH = math.radians(65)
Q = P / (1 + E * math.cos(TH)) * np.array([math.cos(TH), math.sin(TH)])
PTS = conic(P, E)
assert np.allclose(np.linalg.norm(PTS - F, axis=1) + np.linalg.norm(PTS - F2, axis=1), 2 * A, atol=1e-12)
assert abs(np.linalg.norm(TOP - F) - A) < 1e-12 and abs(np.linalg.norm(TOP - F2) - A) < 1e-12
assert abs(B ** 2 + CC ** 2 - A ** 2) < 1e-12 and abs(B - 1.6) < 1e-12

ALT = ("Two panels with the same ellipse and its two foci F and F'. Left: a string goes from F' to a point Q of the "
       "ellipse and on to F; the two parts r' and r add up to 2a. Right: at the top end B of the minor axis the "
       "two parts of the string are equal, each of length a; with the centre C they make a right triangle with "
       "the sides b, c and a, so b squared plus c squared is a squared.")


def base(c):
    c.view(-A - CC - 0.25, A - CC + 0.25, -B - 0.55, B + 0.3)
    c.path(PTS, color="accent", width=style.CURVE)
    c.segment((-A - CC - 0.15, 0), (A - CC + 0.15, 0), color="muted", width=style.CONSTR)
    c.point(F, r=2.4)
    c.point(F2, r=2.4)
    c.label(F, "F", pos="below", size="footnotesize")
    c.label(F2, "F'", pos="below", size="footnotesize")


@figure("m1-12-ellipse-string", size=(FULL, 2.3), panels=2, alt=ALT)
def ellipse_string(pa, pb):
    base(pa)
    pa.segment(F2, Q, width=style.VECTOR)
    pa.segment(Q, F, width=style.VECTOR)
    pa.point(Q, r=2.0)
    pa.label(Q, "Q", pos="above", size="footnotesize")
    pa.label((F2 + Q) / 2, "r'", pos="above left", size="footnotesize")
    pa.label((F + Q) / 2, "r", pos="right", size="footnotesize")
    pa.label((-CC, -B - 0.3), "r + r' = 2a", size="footnotesize")
    pa.caption = "the string"

    base(pb)
    pb.segment(F2, TOP, width=style.VECTOR)
    pb.segment(TOP, F, width=style.VECTOR)
    pb.segment(C, TOP, color="muted", width=style.CTRL, dash="dashed")
    pb.right_angle(C, F, TOP)
    pb.point(C, r=1.6)
    pb.label(C, "C", pos="below", size="footnotesize")
    pb.point(TOP, r=2.0)
    pb.label(TOP, "B", pos="above", size="footnotesize")
    pb.label((F2 + TOP) / 2, "a", pos="above left", size="footnotesize")
    pb.label((F + TOP) / 2, "a", pos="above right", size="footnotesize")
    pb.label((C + TOP) / 2, "b", pos="left", size="footnotesize")
    pb.label((C + F) / 2, "c", pos="below", size="footnotesize")
    pb.label((-CC, -B - 0.3), "b^2 + c^2 = a^2", size="footnotesize")
    pb.caption = "the end of the minor axis"
