"""F4, Chapter 2, fig:ctr-closing. Closing the path of the integral of 1/(1 + x^2) in the upper half plane.

(a) The segment from -R to R and the half circle C_R of radius R = 2 (accent, with arrows counterclockwise), which
enclose the pole of 1/(1 + z^2) at i (dot); the pole at -i (hollow) stays outside; the half circle of radius 5 is
dashed. (b) The integral along C_R, pi - 2 arctan R, the part of the closed integral pi that the segment does not
carry (accent), and the bound pi R/(R^2 - 1) of its size (dashed), against R from 1.2 to 10, with the plot cut at
3. At R = 2, 5 and 10 the part is 0.927, 0.395 and 0.199 (dots, asserted), each below its bound.
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts, clip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R = 2.0
RS = [2.0, 5.0, 10.0]


def part(r):
    return math.pi - 2 * math.atan(r)


def bound(r):
    return math.pi * r / (r * r - 1)


assert [round(part(r), 3) for r in RS] == [0.927, 0.395, 0.199]
assert all(part(r) < bound(r) for r in np.linspace(1.01, 50, 500))
ARC = circle_pts(0, R, 0, math.pi, 200)
mid = (ARC[1:] + ARC[:-1]) / 2
assert abs(complex(np.sum(np.diff(ARC) / (1 + mid * mid))).real - part(R)) < 1e-4

ALT = ("(a) A plane with axes x and y. A coloured closed path: the x axis from minus 2 to 2 and a half circle of "
       "radius 2 above it, with arrows counterclockwise. A dot at i lies inside it, a hollow dot at minus i lies "
       "below the axis outside it, and a larger dashed half circle of radius 5 surrounds both. (b) A graph against "
       "the radius from 1.2 to 10. The coloured curve, the part of the half circle, falls from about 1.4 toward 0; "
       "the dashed bound lies above it everywhere, falling from off the top of the plot. Dots mark the values at "
       "2, 5 and 10.")


@figure("f4-02-closing", size=(FULL, 2.1), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def closing(a, b):
    a.view(-5.8, 6.2, -1.9, 5.7)
    zaxes(a, -5.5, 5.5, -1.6, 5.4, xticks=[-5, -2, 2, 5], yticks=[1, 2, 5])
    loop = np.concatenate([np.linspace(-R, R, 100), ARC[1:]])
    a.path(xy(loop), color="accent", width=style.CURVE)
    along(a, xy(loop), 0.25, color="accent", width=style.CURVE)
    along(a, xy(loop), 0.75, color="accent", width=style.CURVE)
    a.path(xy(circle_pts(0, 5.0, 0, math.pi, 200)), color="ink", width=style.CTRL, dash="dashed")
    a.point((0.0, 1.0), "i", pos="right", r=2.0)
    a.point((0.0, -1.0), "-i", pos="right", r=2.0, hollow=True)
    a.caption = "the closed path"

    f = ph.Frame(b, (0, 10), (0, 3), box=(0, 0, 2.4, 1.9))
    f.axes("R", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3], grid=False)
    rs = np.linspace(1.2, 10, 400)
    f.curve((rs, [part(r) for r in rs]), color="accent", width=style.CURVE)
    for q in clip(f, rs, [bound(r) for r in rs]):
        b.path(q, color="ink", width=style.VECTOR, dash="dashed")
    for r in RS:
        f.point(r, part(r), r=1.8)
    b.caption = "the part of the half circle"
