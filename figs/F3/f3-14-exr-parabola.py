"""F3, Chapter 14, fig:fsr-exr-parabola. The parabola t^2 on -pi < t < pi, repeated with the period 2 pi.

The periodic parabola (accent) over three periods, with the points t = 0 and t = pi marked. It is even and has no jump,
but it has a corner at each odd multiple of pi; its mean is pi^2/3 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

PI = math.pi
X = np.linspace(-3 * PI, 3 * PI, 1801)
Y = (X - 2 * PI * np.floor((X + PI) / (2 * PI))) ** 2
_x = (np.arange(20000) + 0.5) / 20000 * 2 * PI - PI
assert abs(np.mean(_x ** 2) - PI ** 2 / 3) < 1e-6

ALT = ("A graph of a periodic signal against t from minus 3 pi to 3 pi. On each period from an odd multiple of pi to "
       "the next it is the parabola t squared, shifted, so it is a row of U shapes that meet in corners at height pi "
       "squared at t = minus pi and pi, and touch zero at t = 0 and plus or minus 2 pi. Two dots mark t = 0 and "
       "t = pi.")


@figure("f3-14-exr-parabola", size=(3.6, 1.8), alt=ALT)
def parabola(c):
    f = ph.Frame(c, (-3 * PI, 3 * PI), (0, 11.5), box=(0, 0, 3.0, 1.4))
    f.axes("", "", xticks=(-2 * PI, -PI, 0, PI, 2 * PI), yticks=(PI ** 2,), yticklabels=(r"\pi^2",),
           xticklabels=(r"-2\pi", r"-\pi", "0", r"\pi", r"2\pi"), yat=-3 * PI)
    c.label(f(3 * PI, 0) + (0.2, 0), r"t", pos="right", gap=2)
    c.label(f(-3 * PI, 11.5) + (0, 0.15), r"s", pos="right", gap=2)
    f.curve((X, Y), color="accent", width=style.VECTOR)
    c.point(f(0, 0), color="ink", r=1.8)
    c.point(f(PI, PI ** 2), color="ink", r=1.8)
