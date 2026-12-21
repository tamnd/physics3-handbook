"""F3, Chapter 2, fig:ser-pendulum-geometry. A pendulum released from rest at theta0, seen at the angle theta.

The string is L = 3 units long; the release position at theta0 = 55 degrees is drawn faint, and the mass is at
theta = 25 degrees on its way down. The accent brace marks the drop L(cos theta - cos theta0) = 1.00 units below the
release point, the difference of the two heights (asserted). The velocity arrow is tangent to the arc, at right angles
to the string (asserted), and points toward the bottom; its length is L theta-dot.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 3.0
TH0, TH = 55.0, 25.0
R = 0.2                                         # the radius of the mass


def at(deg):
    a = math.radians(deg)
    return np.array([L * math.sin(a), -L * math.cos(a)])


P0, P = at(TH0), at(TH)
DROP = L * (math.cos(math.radians(TH)) - math.cos(math.radians(TH0)))
assert abs(DROP - (P0[1] - P[1])) < 1e-12 and round(DROP, 2) == 1.0
V = -np.array([math.cos(math.radians(TH)), math.sin(math.radians(TH))])   # the direction of motion, theta falling
assert abs(V @ P) < 1e-12

ALT = ("A pendulum hangs from a pivot under a ceiling. A dashed vertical line goes down from the pivot. A faint string "
       "and a faint circle show the release position at the angle theta 0 from the vertical, and a faint arc shows the "
       "path of the mass. A string of length L holds the mass m at a smaller angle theta, on its way down. A "
       "horizontal line through the release point and one through the mass are joined by a brace, labelled L times "
       "cos theta minus cos theta 0: the drop below the release point. An arrow from the mass, along the arc toward "
       "the bottom, is the velocity L theta dot.")


@figure("f3-02-pendulum-geometry", size=(4.5, 2.7), alt=ALT)
def geometry(c):
    o = np.zeros(2)
    ph.ceiling(c, -0.7, 0.7, 0.0)
    c.helper(o, (0, -L - 0.45))
    c.arc(o, L, -90 - 22, -90 + TH0 + 6, color="light", width=style.CONSTR)
    c.segment(o, P0 - R * P0 / L, color="muted", width=style.CONSTR)
    c.circle(P0, R, color="muted", width=style.CONSTR)
    c.angle(o, (0, -1), P0, r=52, color="muted")
    c.label(1.2 * at((TH + TH0) / 2) / L, "\\theta_0", pos="center", color="mutedtext")
    xb = P0[0] + 0.55
    c.construction(P0 + (R, 0), (xb + 0.1, P0[1]), dash="dashed")
    c.construction(P + (R, 0), (xb + 0.1, P[1]), dash="dashed")
    c.brace((xb, P0[1]), (xb, P[1]), "L(\\cos\\theta - \\cos\\theta_0)", color="accent")
    c.segment(o, P - R * P / L, color="ink", width=style.VECTOR)
    c.label(0.55 * P, "L", pos=TH, gap=3)
    c.angle(o, (0, -1), P, label="\\theta", r=30)
    ph.ball(c, P, R, label="m")
    q = P + R * V
    c.arrow(q, q + 0.95 * V, color="ink", width=style.VECTOR, label="L\\dot\\theta", pos="below")
    c.point(o, r=1.8)
