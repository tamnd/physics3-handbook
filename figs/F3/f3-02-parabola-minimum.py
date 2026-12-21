"""F3, Chapter 2, fig:ser-parabola-minimum. A potential well and the parabola of its Taylor series at the minimum.

The well is the Morse form U = (1 - e^{-(x - 1)})^2 for x from 0.3 to 4 (solid), with its minimum U = 0 at x0 = 1,
where U' = 0 and k = U'' = 2 (asserted by central differences). It is not symmetric: U''' = -6 at x0 (asserted). The
parabola (1/2) k (x - x0)^2 is dashed. The accent line is the energy E = 0.1; the grey band under it is the range of
motion, from 0.725 to 1.380 between the turning points of the well (asserted), close to the 0.684 and 1.316 of the
parabola.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

X0, KS, E = 1.0, 2.0, 0.1
XL, XR, YTOP = 0.3, 4.0, 1.25


def well(x):
    return (1 - np.exp(-(x - X0))) ** 2


def parabola(x):
    return KS / 2 * (x - X0) ** 2


h = 1e-3
assert abs(well(X0)) < 1e-15 and abs((well(X0 + h) - well(X0 - h)) / (2 * h)) < 1e-5
assert abs((well(X0 + h) - 2 * well(X0) + well(X0 - h)) / h ** 2 - KS) < 1e-5
assert abs((well(X0 + 2 * h) - 2 * well(X0 + h) + 2 * well(X0 - h) - well(X0 - 2 * h)) / (2 * h ** 3) + 6) < 1e-3
A, B = X0 - math.log(1 + math.sqrt(E)), X0 - math.log(1 - math.sqrt(E))
assert abs(well(A) - E) < 1e-12 and abs(well(B) - E) < 1e-12 and (round(A, 3), round(B, 3)) == (0.725, 1.38)
assert (round(X0 - math.sqrt(E / (KS / 2)), 3), round(X0 + math.sqrt(E / (KS / 2)), 3)) == (0.684, 1.316)
PL, PR = max(XL, X0 - math.sqrt(2 * YTOP / KS)), X0 + math.sqrt(2 * YTOP / KS)

ALT = ("A graph of a potential energy U against x. The solid curve is a lopsided well: steep on the left, with its "
       "lowest point at x 0, and rising slowly on the right toward a level of about 1. The dashed curve is a "
       "symmetric parabola with the same bottom; it fits the well near x 0 and rises above it farther out, much "
       "more on the right. A horizontal line marks a low energy E, and the region between the well and that line "
       "is shaded grey: the range of motion, where the parabola is close to the well.")


@figure("f3-02-parabola-minimum", size=(4.5, 2.6), alt=ALT)
def parabola_minimum(c):
    f = ph.Frame(c, (0, 4.2), (0, YTOP), box=(0, 0, 4.2, 2.4))
    f.axes("x", "U", xticks=[X0], xticklabels=["x_0"], yticks=[E], yticklabels=["E"], grid=False)
    xs = np.linspace(A, B, 80)
    c.path(np.vstack([f.pts(xs, well(xs)), [f(B, E), f(A, E)]]), color=None, fill=tint("ink", 0.85), closed=True,
           layer=1)
    c.helper(f(X0, 0), f(X0, E))
    c.segment(f(0, E), f(4.2, E), color="accent", width=style.VECTOR)
    f.curve(parabola, PL, PR, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(well, XL, XR, color="ink", width=style.CURVE)
    c.label(f(3.6, float(well(3.6))), "U(x)", pos="below", gap=4)
    c.label(f(1.95, parabola(1.95)), "U(x_0) + \\tfrac12 k(x - x_0)^2", pos="right", gap=4)
