"""M3, Chapter 2, fig:lag-parabola. A bead on the wire y = x^2/(2a), with its coordinate x, and the dashed circle of
radius a that touches the parabola at its lowest point: the circle x^2 + (y - a)^2 = a^2, which agrees with the
parabola to second order there."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _m3_02 as k

A = 1.0
XB = 1.1
ALT = ("A wire bent into an upward parabola y equals x squared over 2 a, with axes x and y through its lowest "
       "point. A bead sits on the right branch, and its coordinate x is marked from the y axis. A dashed circle "
       "of radius a, with its centre on the y axis at the height a, touches the parabola at the bottom and follows "
       "it closely there.")


@figure("m3-02-parabola", size=(0.65 * FULL, 2.2), alt=ALT)
def parabola(c):
    c.view(-2.1, 2.3, -0.45, 2.15)
    c.path([(-2.0, 0.0), (2.0, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, -0.3), (0.0, 2.05)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.0, 0.0), "x", pos="right", gap=3)
    c.label((0.0, 2.05), "y", pos="right", gap=3)
    xs = np.linspace(-1.95, 1.95, 200)
    c.curve(np.stack([xs, xs * xs / (2 * A)], axis=1), color="ink", width=style.CURVE)
    c.circle((0.0, A), A, color="muted", width=style.CTRL, dash="dashed")
    c.segment((0.0, A), (A * math.sin(math.radians(-50)), A - A * math.cos(math.radians(-50))),
              color="muted", width=style.CONSTR)
    c.label((-0.38, 0.62), "a", pos="center")
    b = np.array([XB, XB * XB / (2 * A)])
    c.circle(b, 0.07, color=None, fill=k.BODY)
    c.circle(b, 0.07, color="ink", width=ph.PART)
    ph.dimension(c, (0.0, -0.22), (XB, -0.22), "x", offset=0.0)
    c.segment((XB, b[1] - 0.08), (XB, -0.22), color="muted", width=style.CONSTR)
    c.text((1.75, 1.75), r"$y = x^2/(2a)$", pos="left")
