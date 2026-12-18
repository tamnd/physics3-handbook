"""M1, Chapter 12, fig:exr-free-body-areas. A body with no force on it sweeps equal areas about any point.

The body moves along a straight line at constant velocity v; its positions P_0 to P_4 are at equal steps of time,
so at equal distances. The triangles O P_i P_(i+1) have the same base and the same height d, the distance of O from
the line, so they have equal areas (@exr:free-body-areas). The program checks the four areas.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

D = 1.0
XS = [-1.6, -0.6, 0.4, 1.4, 2.4]
P = [np.array([x, D]) for x in XS]


def area(a, b):
    return 0.5 * abs(a[0] * b[1] - a[1] * b[0])


AREAS = [area(P[i], P[i + 1]) for i in range(4)]
assert max(AREAS) - min(AREAS) < 1e-12

ALT = ("A point O below a horizontal straight line. Five dots on the line, equally spaced, mark the body at equal "
       "steps of time, and an arrow v along the line shows its velocity. Lines join O to each dot; the four thin "
       "triangles between them are shaded in turn. A dashed line from O meets the line at a right angle and has "
       "the length d.")


@figure("m1-12-exr-free-body-areas", size=(WIDE, 1.7), alt=ALT)
def free_body_areas(c):
    for i in range(4):
        c.region([(0, 0), P[i], P[i + 1]], color="accent", k=0.75 if i % 2 == 0 else 0.88)
    c.segment((-2.1, D), (2.9, D), width=style.VECTOR)
    for p in P:
        c.segment((0, 0), p, color="muted", width=style.CONSTR)
    c.arrow((2.4, D), (3.2, D), width=style.CURVE, label=r"\mathbf{v}", pos="above")
    c.segment((0, 0), (0, D), color="muted", width=style.CTRL, dash="dashed")
    c.right_angle((0, D), (0, 0), (1, D))
    c.label((0, D / 2), "d", pos="right")
    for i, p in enumerate(P):
        c.point(p, r=2.0)
        c.label(p, f"P_{i}", pos="above")
    c.point((0, 0), r=2.2)
    c.label((0, 0), "O", pos="below")
