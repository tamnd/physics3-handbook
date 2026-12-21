"""F3, Chapter 2, fig:ser-sin-error. The error of the small-angle rule and its bound theta^3/6 (@eq:ser-sin-bound).

theta - sin(theta) (solid) and theta^3/6 (dashed) for theta from 0 to 1.5 rad. At 0.5 they are 0.0206 and 0.0208,
as the text says; at 1.5 they are 0.5025 and 0.5625 (asserted). The angle 14 degrees = 0.2443 rad of
@ex:ser-one-percent is marked (accent): there theta - sin(theta) = 0.00242 and theta^3/6 = 0.00243, and the relative
error (theta - sin theta)/sin theta is 1.0 percent (asserted). The bound is above the error at every angle (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def err(t):
    return t - np.sin(t)


def bound(t):
    return t ** 3 / 6


T14 = math.radians(14)
assert round(T14, 4) == 0.2443
assert round(err(T14), 5) == 0.00242 and round(bound(T14), 5) == 0.00243
assert round(100 * err(T14) / math.sin(T14), 1) == 1.0
assert round(err(0.5), 4) == 0.0206 and round(bound(0.5), 4) == 0.0208
assert round(err(1.5), 4) == 0.5025 and round(bound(1.5), 4) == 0.5625
TT = np.linspace(0.01, 1.5, 300)
assert np.all(err(TT) < bound(TT))

ALT = ("A graph against theta from 0 to 1.5 radians of the error theta minus sin theta, solid, and of the bound theta "
       "cubed over 6, dashed. Both start flat at 0 and rise like a cube. Up to about 0.6 radians the two curves lie "
       "on top of each other; beyond, the error stays below the bound, and at 1.5 radians it is 0.50 against 0.56. A "
       "dot on the axis marks 14 degrees, where the error is only 0.0024.")


@figure("f3-02-sin-error", size=(4.5, 2.6), alt=ALT)
def sin_error(c):
    f = ph.Frame(c, (0, 1.5), (0, 0.6), box=(0, 0, 3.8, 2.4))
    f.axes("\\theta", "", "rad", xticks=[0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5], yticks=[0, 0.2, 0.4, 0.6])
    f.curve(bound, 0, 1.5, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(err, 0, 1.5, color="ink", width=style.CURVE)
    c.label(f(1.5, bound(1.5)), "\\theta^3/6", pos="right", gap=3)
    c.label(f(1.5, err(1.5)), "\\theta - \\sin\\theta", pos="right", gap=3)
    f.point(T14, err(T14), color="accent", r=2.2)
    c.label(f(T14, err(T14)), "14^\\circ", pos="above", color="accent", gap=5)
