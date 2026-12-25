"""Q2, Chapter 1, fig:wfn-strip. A probability density with a narrow strip at x and an interval from x_1 to x_2.

The curve is an example without units: a sum of two bells of the weights 0.6 and 0.4, so that its area is 1, asserted.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def bell(x, m, s):
    return math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def f(x):
    return 0.6 * bell(x, 3.0, 0.8) + 0.4 * bell(x, 5.8, 1.0)


assert abs(sum(f(-5 + 0.01 * k) for k in range(2000)) * 0.01 - 1) < 1e-6
ALT = ("A curve with a high hump on the left and a lower one on the right, the probability density against x. Under "
       "the high hump stands one narrow strip of the width d x at the place x, from the axis up to the curve. Under "
       "the right hump the area between x 1 and x 2 is shaded.")


@figure("q2-01-strip", size=(WIDE, 2.3), alt=ALT)
def strip(c):
    g = ph.Frame(c, (0, 9), (0, 0.33), box=(0, 0, 8.0, 3.5))
    g.axes("x", r"|\Psi|^2", "", "", xticks=[], yticks=[])
    c.region([g(5.2, 0)] + [g(5.2 + 0.05 * k, f(5.2 + 0.05 * k)) for k in range(33)] + [g(6.8, 0)], color="accent")
    c.polygon([g(2.3, 0), g(2.3, f(2.42)), g(2.54, f(2.42)), g(2.54, 0)], fill="accent!55", color="accent",
              width=style.CONSTR)
    g.curve(f, color="accent")
    c.label(g(2.3, 0), "x", pos="below")
    c.label(g(5.2, 0), "x_1", pos="below")
    c.label(g(6.8, 0), "x_2", pos="below")
    c.arrow(g(1.5, 0.05), g(2.3, 0.05), color="ink", width=style.CTRL)
    c.arrow(g(3.34, 0.05), g(2.54, 0.05), color="ink", width=style.CTRL)
    c.label(g(3.34, 0.05), r"\mathrm{d}x", pos="right")
