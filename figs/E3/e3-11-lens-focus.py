"""E3, Chapter 11, fig:fop-lens-focus. A lens brings each plane wave from a grating to one point of its focal
plane.

A schematic drawn to scale in its own units: a grating (an upright line of dashes) at x = -0.45, close in front of
a thin lens at x = 0 (lens of _e3_03, half height 1.5), lit by a plane wave from the left (three ink arrows). The
grating sends out three plane waves, the orders m = -1, 0, 1, at the angles with tan(theta) = 0.27 m (far larger
than for a real grating), each drawn as a bundle of three parallel rays from the heights -0.5, 0 and 0.5 of the
grating, in its own colour and dash (the series colours 1 to 3). At the lens each ray turns toward the point
(f, f tan(theta)) of the focal plane, f = 3.6 units: so the three rays of one bundle meet at one point (asserted:
each ray reaches x = f at the height f tan(theta)). The focal plane is the upright line at x = f, marked "focal
plane" and with the distance f from the lens. The orders are labelled by their dots, and the height of the dot of
the order 1 from the axis is marked "X = lambda f/d", the small-angle form of f tan(theta) with sin(theta) =
lambda/d.
"""

import numpy as np

from _e3_03 import axis, lens
from _e3_11 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

XG = -0.45
LH = 1.5
FD = 3.6
TAN = 0.27
YS = (-0.5, 0.0, 0.5)
STYLE = {-1: ("series3", "dotted"), 0: ("series1", "solid"), 1: ("series2", "dashed")}


def bundle(m):
    """The rays of the order m, each as its three points: on the grating, on the lens, in the focal plane."""
    t = TAN * m
    return [(np.array([XG, y]), np.array([0.0, y - XG * t]), np.array([FD, FD * t])) for y in YS]


for _m in (-1, 0, 1):
    for _p, _q, _r in bundle(_m):
        assert abs((_q[1] - _p[1]) / (_q[0] - _p[0]) - TAN * _m) < 1e-12 and abs(_r[1] - FD * TAN * _m) < 1e-12

ALT = ("A plane wave comes from the left, drawn as three arrows, onto a grating that stands close in front of a "
       "thin lens. Three bundles of parallel rays leave the grating, each bundle three rays in its own colour and "
       "dash: the order 0 straight on, the order 1 tilted up and the order minus 1 tilted down. The lens bends the "
       "rays of each bundle so that they meet at one point of the focal plane, an upright line a distance f behind "
       "the lens: the order 0 on the axis, the order 1 above it and the order minus 1 below. The height of the dot "
       "of the order 1 above the axis is marked X = lambda f over d.")


@figure("e3-11-lens-focus", size=(W(1.0), 2.35), alt=ALT)
def lens_focus(c):
    axis(c, -2.3, FD + 0.06)
    for y in YS:
        c.arrow((-2.3, y), (-1.25, y), color="ink", width=style.VECTOR)
        c.segment((-1.25, y), (XG, y), color="ink", width=style.VECTOR)
    c.segment((XG, -1.25), (XG, 1.25), color="ink", width=1.4, dash="densely dashed")
    c.text((XG, 1.25), "grating", pos="above left", gap=2)
    lens(c, 0.0, LH)
    c.text((0.0, LH), "lens", pos="above", gap=3)
    for m in (0, 1, -1):
        col, dash = STYLE[m]
        for p, q, r in bundle(m):
            c.path([p, q, r], color=col, width=style.CURVE, dash=dash)
    c.segment((FD, -1.45), (FD, 1.45), color="ink", width=style.CURVE)
    c.text((FD, 1.45), "focal plane", pos="above", gap=3)
    for m in (-1, 0, 1):
        col, _ = STYLE[m]
        c.point((FD, FD * TAN * m), color=col, r=2.3)
        c.label((FD, FD * TAN * m), rf"m = {m}" if m >= 0 else r"m = -1", pos="right", gap=4)
    ph.dimension(c, (FD, -1.75), (0.0, -1.75), "f", ext=False, color="ink")
    c.segment((0.0, -LH), (0.0, -1.85), color="ink", width=style.CONSTR)
    c.segment((FD, -1.45), (FD, -1.85), color="ink", width=style.CONSTR)
    xd = FD + 1.05
    for y in (0.0, FD * TAN):
        c.segment((FD + 0.72, y), (xd + 0.1, y), color="ink", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (xd, FD * TAN), (xd, 0.0), r"X = \lambda f/d", ext=False, color="ink")
