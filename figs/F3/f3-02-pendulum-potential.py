"""F3, Chapter 2, fig:ser-pendulum-potential. The potential energy of a pendulum and its parabola.

U/(mgL) = 1 - cos(theta) (solid) and theta^2/2 (dashed, theta in rad), for theta from -180 to 180 degrees, with the y
axis from 0 to 2.5; the parabola is cut there, at |theta| = sqrt(5) rad = 128.1 degrees (asserted). The true well is
below the parabola at every angle but 0 (asserted). At 90 degrees (accent) the true value is 1 and the parabola gives
pi^2/8 = 1.2337, 23 percent too high (asserted); the text prints 1.234.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

YTOP = 2.5


def true(deg):
    return 1 - np.cos(np.radians(deg))


def parabola(deg):
    return np.radians(deg) ** 2 / 2


CUT = math.degrees(math.sqrt(2 * YTOP))
assert round(CUT, 1) == 128.1
DD = np.linspace(-180, 180, 721)
assert np.all(true(DD[DD != 0]) < parabola(DD[DD != 0]))
assert abs(true(90.0) - 1) < 1e-12 and round(parabola(90.0), 4) == 1.2337 and round(parabola(90.0), 3) == 1.234
assert round(100 * (parabola(90.0) / true(90.0) - 1)) == 23

ALT = ("A graph of U over m g L against theta from minus 180 to 180 degrees. The solid curve, 1 minus cos theta, is a "
       "well with its bottom at 0 and its top at 2 at plus and minus 180 degrees. The dashed parabola theta squared "
       "over 2 has the same bottom but rises faster and leaves the top of the graph, at 2.5, near plus and minus 128 "
       "degrees. At 90 degrees two dots mark the true value 1 and the value of the parabola, pi squared over 8 = "
       "1.234, which is 23 percent too high.")


@figure("f3-02-pendulum-potential", size=(4.5, 2.6), alt=ALT)
def pendulum_potential(c):
    f = ph.Frame(c, (-180, 180), (0, YTOP), box=(0, 0, 4.0, 2.3))
    f.axes("\\theta", "U/(mgL)", xticks=[-180, -90, 0, 90, 180],
           xticklabels=["-180^\\circ", "-90^\\circ", "0", "90^\\circ", "180^\\circ"],
           yticks=[0, 0.5, 1, 1.5, 2, 2.5], yat=-180)
    f.curve(parabola, -CUT, CUT, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(true, -180, 180, color="ink", width=style.CURVE)
    c.label(f(120, float(true(120))), "1 - \\cos\\theta", pos="below right", gap=3)
    c.label(f(-110, float(parabola(-110))), "\\theta^2/2", pos="right", gap=4)
    c.segment(f(90, 1), f(90, float(parabola(90.0))), color="accent", width=style.VECTOR)
    f.point(90, 1, color="accent", r=2.2)
    f.point(90, float(parabola(90.0)), color="accent", r=2.2)
    c.label(f(90, float(parabola(90.0))), "\\pi^2/8 = 1.234", pos="above left", color="accent", gap=3)
    c.text(f(90, 1), "23 percent too high", pos="below right", color="accent", gap=3)
