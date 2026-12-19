"""M1, Chapter 2, fig:summary-vectors.

The vectors of the chapter on one path: the position vector r from the origin O to the body P, the velocity v along
the tangent, and the acceleration a with its part a_par along the path and a_perp toward the centre of the circle of
curvature (radius rho), drawn dashed. The path is y = 0.35 x^2 - 0.1 x^3 / 3 + 0.6 in the units of the drawing; at
P (x = 1.0) the program computes the tangent, the normal and the radius of curvature.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph


def f(x):
    return 0.35 * x * x - 0.1 * x ** 3 / 3 + 0.6


def df(x):
    return 0.7 * x - 0.1 * x * x


def d2f(x):
    return 0.7 - 0.2 * x


X = 1.0
P = np.array([X, f(X)])
TAN = np.array([1.0, df(X)]) / math.hypot(1.0, df(X))
NOR = np.array([-TAN[1], TAN[0]])                       # toward the inner side: the path bends up (f'' > 0)
RHO = (1 + df(X) ** 2) ** 1.5 / abs(d2f(X))
assert d2f(X) > 0 and 2.0 < RHO < 4.0
AP, AN = 0.45, 0.8                                      # the parts of a in the drawing

ALT = ("A curved path bends upward from left to right. An arrow r goes from the origin O to a point P on the path. "
       "At P the velocity v points along the tangent, and the acceleration a points up and to the inner side of the "
       "bend. Dashed lines split a into a part along the tangent and a part toward the centre of a dashed circle that "
       "fits the path at P, of radius rho.")


@figure("m1-02-summary-vectors", size=(WIDE, 2.6), alt=ALT)
def summary(c):
    xs = np.linspace(-1.2, 3.2, 120)
    c.curve(np.stack([xs, f(xs)], axis=1), color="accent")
    o = np.array([-0.8, -0.4])
    c.point(o, "O", pos="below left")
    c.arrow(o, P, color="ink", label=r"\mathbf{r}", at=0.5, pos="above left")
    c.point(P, "P", pos="below right")
    c.arrow(P, P + 1.1 * TAN, color="ink", width=1.0, label=r"\mathbf{v}", pos="right")
    a = AP * TAN + AN * NOR
    ph.components(c, P, a, labels=(r"a_\parallel", r"a_\perp"), axis=math.degrees(math.atan2(TAN[1], TAN[0])),
                  pos=("below", "left"))
    c.arrow(P, P + a, color="ink", width=1.2, label=r"\mathbf{a}", pos="above right")
    ctr = P + RHO * NOR
    c.arc(ctr, RHO, math.degrees(math.atan2(-NOR[1], -NOR[0])) - 35, math.degrees(math.atan2(-NOR[1], -NOR[0])) + 35,
          color="muted", width=0.5, dash="dashed")
    c.point(ctr, None, r=1.2, color="muted")
    c.helper(P + 1.0 * NOR, ctr)
    c.label(P + (RHO * 0.7) * NOR, r"\rho", pos="right", color="muted")
