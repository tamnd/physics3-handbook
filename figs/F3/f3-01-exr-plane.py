"""F3, Chapter 1, fig:vec-exr-plane. An aircraft that points a little west of north in a wind from the west.

The set-up of @exr:vec-plane-wind. The aircraft flies at 250 km/h through the air and the wind blows to the east at
60 km/h. The drawing turns the aircraft by the angle that the exercise asks for, asin(60/250) = 13.9 degrees
(asserted), but does not mark it; the dashed line is its path over the ground, due north.
"""

import math

import numpy as np

from phb.figlib import figure, style

V, U = 250.0, 60.0
BETA = math.degrees(math.asin(U / V))
assert abs(BETA - 13.9) < 0.05

# an aircraft seen from above, nose along +y, 1 unit long
PLANE = np.array([(0, 0.5), (0.05, 0.42), (0.06, 0.12), (0.45, -0.02), (0.45, -0.08), (0.06, -0.02), (0.04, -0.32),
                  (0.16, -0.42), (0.16, -0.47), (0, -0.44)])
PLANE = np.vstack([PLANE, PLANE[-2:0:-1] * (-1, 1)])

ALT = ("A view from above, with an arrow N for north. An aircraft in the middle points a little to the left of "
       "north, and an arrow from its nose along its heading is labelled 250 km/h. A dashed line from the aircraft "
       "goes straight up: its path over the ground, due north. At the left, three short grey arrows point to the "
       "right: the wind from the west, labelled 60 km/h.")


def turn(pts, deg):
    t = math.radians(deg)
    r = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return np.asarray(pts) @ r.T


@figure("f3-01-exr-plane", size=(3.0, 2.4), alt=ALT)
def plane(c):
    o = np.array([0.0, 0.0])
    c.polygon(turn(PLANE * 0.9, BETA) + o, fill="light", color="ink", width=style.CTRL)
    nose = o + turn([(0, 0.45)], BETA)[0]
    c.arrow(nose, nose + turn([(0, 1.1)], BETA)[0], color="accent", width=style.CURVE,
            label="250\\ \\mathrm{km/h}", pos="left")
    c.segment(o + (0, 0.5), o + (0, 1.9), color="muted", width=style.CTRL, dash="dashed")
    c.text(o + (0, 1.9), "path over the ground", pos="above", size="footnotesize", color="mutedtext")
    for y in (-0.45, 0.15, 0.75):
        c.arrow((-1.75, y), (-1.05, y), color="muted", width=style.VECTOR)
    c.label((-1.4, 0.75), "60\\ \\mathrm{km/h}", pos="above")
    c.text((-1.4, -0.45), "wind", pos="below", size="footnotesize", color="mutedtext")
    n0 = np.array([1.35, 1.0])
    c.arrow(n0, n0 + (0, 0.6), width=style.AXIS)
    c.text(n0 + (0, 0.6), "N", pos="above")
