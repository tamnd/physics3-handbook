"""F4, Chapter 13, fig:var-exr-mirror. Light inside a round mirror, for exr:var-round-mirror.

A round mirror of radius 1.0 m with A and B on a diameter, 0.50 m from the centre O on either side. The path A P B
through the top point (accent), at phi = 90 degrees, is 2.236 m long and obeys the law of reflection: the radius OP
halves the angle APB. A neighbouring path through the point at phi = 60 degrees (ink) is 2.189 m. The ellipse with
foci A and B through P (dashed, half axes 1.118 m and 1.000 m) lies outside the mirror next to P, so every path
through a nearby point of the mirror is shorter: the length is a maximum.
"""

import math

import numpy as np

from phb.figlib import figure, style

R, D = 1.0, 0.5
A, B = np.array([-D, 0.0]), np.array([D, 0.0])
P = np.array([0.0, R])
Q = np.array([R * math.cos(math.radians(60)), R * math.sin(math.radians(60))])


def length(p):
    return float(np.hypot(*(p - A)) + np.hypot(*(p - B)))


assert round(length(P), 3) == 2.236 and round(length(Q), 3) == 2.189
SA, SB = math.sqrt(R * R + D * D), R
assert round(SA, 3) == 1.118 and Q[0] ** 2 / SA ** 2 + Q[1] ** 2 < 1

ALT = ("A circle stands for a round mirror, with its centre O and two points A and B on a horizontal diameter, "
       "halfway from the centre to the rim on either side. A path in the accent colour goes from A up to the top "
       "point P of the circle and down to B, symmetric about the upright radius OP. A second path in ink goes from "
       "A to a point on the rim 60 degrees from the diameter, to the right of P, and on to B. A dashed radius goes "
       "to that point, and an arc at O marks its angle phi from the diameter. A dashed ellipse with A and B as "
       "foci passes through P and lies a little outside the circle on both sides of P.")


@figure("f4-13-exr-mirror", size=(3.0, 2.9), alt=ALT)
def mirror(c):
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([SA * np.cos(t), SB * np.sin(t)], axis=1), color="muted", width=style.CTRL, dash="dashed")
    c.circle((0, 0), R, color="ink", width=style.CURVE)
    c.path([(-R, 0), (R, 0)], color="ink", width=style.GRID, dash="dashed")
    c.path([(0, 0), P], color="ink", width=style.GRID, dash="dashed")
    c.path([(0, 0), Q], color="ink", width=style.GRID, dash="dashed")
    c.path([A, Q, B], color="ink", width=style.CTRL)
    c.path([A, P, B], color="accent", width=style.CURVE)
    c.angle((0, 0), (1, 0), Q, label="\\varphi", r=14)
    c.point((0, 0), "O", pos="below", r=1.8)
    c.point(A, "A", pos="below", r=2.2)
    c.point(B, "B", pos="below", r=2.2)
    c.point(P, "P", pos="above", r=2.2, color="accent", lcolor="accent")
    c.point(Q, r=2.2)
