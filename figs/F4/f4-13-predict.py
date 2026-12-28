"""F4, Chapter 13, fig:var-predict. Three tracks for the prediction, drawn to scale in metres.

All three go from the start (0, 0) to the end 2.0 m along and 1.0 m down (the depth drawn downward).
(a) The straight ramp. (b) A drop of 1.0 m straight down, a corner rounded with a radius of 0.12 m, and a level run
of 2.0 m. (c) The arc of the circle with its centre at (1.25, 0) and the radius 1.25 m: it starts straight down,
passes the depth 1.25 m at x = 1.25 m, 25 cm below the end, and meets the end at the angle 126.9 degrees turned.
"""

import math

import numpy as np
from _f4_13 import H, TH_END, X, circle

from phb.figlib import WIDE, figure, style

RC = 0.12

ALT = ("Three small drawings of tracks from a start at the top left to an end 2 metres along and 1 metre down. (a) "
       "A straight ramp. (b) A drop straight down, a rounded corner, and a level run to the end. (c) An arc of a "
       "circle that starts straight down, dips a quarter of a metre below the end and rises to it.")

cx, cy = circle(TH_END)
assert abs(cx - X) < 1e-12 and abs(cy - H) < 1e-12 and round(math.degrees(TH_END), 1) == 126.9


def ends(c):
    c.point((0, 0), r=2.0)
    c.point((X, -H), r=2.0)
    c.path([(-0.15, 0), (X + 0.15, 0)], color="light", width=style.CONSTR, dash="dashed")


@figure("f4-13-predict", size=(WIDE, 1.45), panels=3, alt=ALT)
def predict(a, b, c):
    a.path([(0, 0), (X, -H)], color="ink", width=style.CURVE)
    ends(a)
    a.caption = "straight ramp"
    th = np.linspace(math.pi, 1.5 * math.pi, 30)
    corner = np.stack([RC + RC * np.cos(th), -H + RC + RC * np.sin(th)], axis=1)
    b.path([(0, 0)] + list(corner) + [(X, -H)], color="ink", width=style.CURVE)
    ends(b)
    b.caption = "drop and level run"
    x, y = circle(np.linspace(0, TH_END, 200))
    c.path(np.stack([x, -y], axis=1), color="ink", width=style.CURVE)
    ends(c)
    c.caption = "arc of a circle"
