"""M1, Chapter 2, fig:curvature-circle.

The circle that fits a path best at a point has the radius of curvature rho as its radius. The path is the parabola
y = x^2 / 4 (units of the drawing): at its vertex rho = 2, and at x = 1.6 rho = 2 (1 + (x/2)^2)^(3/2) = 4.2. The centre
lies on the normal, on the inner side of the bend.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure


def y(x):
    return x * x / 4


def rho(x):
    return 2 * (1 + (x / 2) ** 2) ** 1.5


assert abs(rho(0) - 2) < 1e-12 and abs(rho(1.6) - 4.200) < 0.001


def centre(x):
    d = x / 2
    n = np.array([-d, 1.0]) / math.hypot(d, 1.0)
    return np.array([x, y(x)]) + rho(x) * n


ALT = ("A parabola opens upward. At its lowest point a small circle of radius rho_1 fits the curve. Further up the "
       "right branch, where the curve bends less, a much larger circle of radius rho_2 fits it. The radii go from "
       "the points of contact to the centres, on the inner side of the curve.")


@figure("m1-02-curvature-circle", size=(WIDE, 2.6), alt=ALT)
def curvature(c):
    c.view(-4.5, 7.0, -0.6, 5.2)
    c.function(y, -4.2, 4.4, color="ink", width=1.0)
    for x, name in ((0.0, r"\rho_1"), (1.6, r"\rho_2")):
        p, q = np.array([x, y(x)]), centre(x)
        c.circle(q, rho(x), color="accent", width=0.7, dash="dashed")
        c.arrow(q, p, color="accent", width=0.8)
        c.label((p + q) / 2, name, pos="left" if x == 0 else "right", color="accent")
        c.point(p, None)
        c.point(q, None, r=1.2, color="accent")
