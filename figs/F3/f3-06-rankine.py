"""F3, Chapter 6, fig:dvc-rankine. The Rankine vortex: rigid rotation in a core of radius a, a vortex outside it.

v = Omega r for r < a and Omega a^2/r for r > a; the curl is 2 Omega inside and zero outside (asserted by central
differences of the plane field at r = 0.5 a and 2 a). The axes are in the units a and Omega a; (a) the speed, (b) the
curl, with a dotted line at r = a.
"""

import math

import numpy as np
from _f3_06 import curl2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, OM = 1.0, 1.0


def speed(r):
    return OM * r if r < A else OM * A * A / r


def field(x, y):
    r = math.hypot(x, y)
    return speed(r) / r * np.array([-y, x])


assert abs(curl2(field, 0.3, 0.4) - 2 * OM) < 1e-6 and abs(curl2(field, 1.2, 1.6)) < 1e-6

ALT = ("Two graphs against the distance r from the axis, from 0 to 4 a. (a) The speed: a straight line rising from "
       "zero to Omega a at r equals a, then a curve falling as one over r, to a quarter of that at 4 a. (b) The "
       "curl: a flat line at 2 Omega from zero to a, and zero beyond a. A dotted line marks r equals a in both.")


@figure("f3-06-rankine", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def rankine(a, b):
    f = ph.Frame(a, (0, 4), (0, 1.15), box=(0, 0, 2.4, 1.4))
    f.axes("r", "v", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 1.0],
           xticklabels=["0", "a", "2a", "3a", "4a"], yticklabels=["0", "\\Omega a"], grid=False)
    a.segment(f(1, 0), f(1, 1.15), color="muted", width=style.CTRL, dash="dotted")
    f.curve(speed, 0, 4, n=400)
    a.text(f(0.5, 1.1), "core", pos="center", size="small", color="mutedtext")
    a.caption = "the speed"

    g = ph.Frame(b, (0, 4), (0, 2.3), box=(0, 0, 2.4, 1.4))
    g.axes("r", "(\\nabla\\times\\mathbf{v})_z", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 2],
           xticklabels=["0", "a", "2a", "3a", "4a"], yticklabels=["0", "2\\Omega"], grid=False)
    b.segment(g(1, 0), g(1, 2.3), color="muted", width=style.CTRL, dash="dotted")
    b.path([g(0, 2), g(1, 2)], color="accent", width=style.CURVE)
    b.path([g(1, 0), g(4, 0)], color="accent", width=style.CURVE)
    b.point(g(1, 2), r=1.6, color="accent")
    b.point(g(1, 0), r=1.6, color="accent", hollow=True)
    b.caption = "the curl"
