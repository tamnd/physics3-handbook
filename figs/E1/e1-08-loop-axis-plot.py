"""E1, Chapter 8, fig:bsv-loop-axis-plot. The field on the axis of a loop, eq:bsv-loop-axis, in units of its centre
value B0 = mu0 I/(2R), against z/R. The dots are an independent check: the loop is replaced by a regular polygon of 48
straight sides with its corners on the circle, and the field of each side on the axis comes from eq:bsv-finite-wire
(the side at the distance d = sqrt(z^2 + (R cos(pi/48))^2) from the point, seen under +-beta with
sin(beta) = s/sqrt(s^2 + d^2), s the half side), times the part R cos(pi/48)/d along the axis. The dots agree with the
curve to 1 percent (assert). The thin line is the far field B0 R^3/|z|^3, within 10 percent of the curve beyond
|z| = 5R (assert)."""

import math

import numpy as np
from _e1_02 import Frame
from _e1_08 import loop_axis

from phb.figlib import WIDE, figure, style

N = 48


def polygon_axis(z):
    """The axial field of the 48-sided polygon at the height z, in units of mu0 I/(2R) (R = 1)."""
    rc = math.cos(math.pi / N)
    s = math.sin(math.pi / N)
    d = math.hypot(z, rc)
    one = (1 / (4 * math.pi * d)) * 2 * s / math.hypot(s, d)  # mu0 I = 1
    return N * one * rc / d / (1 / 2)  # in units of mu0 I/(2R) with mu0 I = 1, R = 1


ZD = np.arange(-5, 5.01, 0.5)
DOTS = [polygon_axis(float(z)) for z in ZD]
assert all(abs(v - float(loop_axis(z))) < 0.01 * float(loop_axis(z)) for z, v in zip(ZD, DOTS))
assert abs(1 / 5**3 / float(loop_axis(5.0)) - 1) < 0.10
ZS = np.linspace(-5, 5, 401)
ZF = np.linspace(1.0, 5, 100)

ALT = ("A graph of the field on the axis of a loop against z over R from minus 5 to 5. The curve is a bell, 1 at "
       "the centre, one third of that at z = R, and close to zero beyond 3R. Dots computed from a polygon of 48 "
       "straight sides lie on the curve. Thin dashed lines on both sides show the far field, which falls as one over "
       "z cubed and joins the curve far out.")


@figure("e1-08-loop-axis-plot", size=(WIDE, 2.2), alt=ALT)
def plot(c):
    f = Frame(c, (-5, 5), (0, 1.1), (0, 0, 4.0, 2.0))
    f.axes(r"z/R", r"B/B_0", xticks=(-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5), yticks=(0, 0.25, 0.5, 0.75, 1))
    f.curve(ZS, loop_axis(ZS), color="accent")
    for s in (1, -1):
        f.curve(s * ZF, 1 / ZF**3, color="ink", width=style.CTRL, dash="dashed")
    for z, v in zip(ZD, DOTS):
        f.mark(float(z), v, color="ink")
    c.label(f(1.35, 1 / 1.35**3), r"B_0 R^3/|z|^3", pos="above right", gap=4, halo=True)
    c.text(f(-1.0, float(loop_axis(-1.0))), "exact", pos="above left", color="accent", gap=4)
