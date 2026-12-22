"""F4, Chapter 4, fig:dlt-delta-of-g. A delta of a function: delta(x^2 - 4) is two deltas of weight 1/4.

(a) g(x) = x^2 - 4 (ink) against x from -3 to 3, with its zeros at -2 and 2 (dots) and the tangents of slope -4 and
4 there (dashed). (b) The Gaussian pulse delta_eps(g(x)) of eq:dlt-families with eps = 0.5 in the variable g
(accent): two bumps at x = -2 and 2; the trapezoid area of the right bump over 0 < x < 3 is 0.2515 to 4 places
(asserted), near 1/|g'(2)| = 1/4.
"""

import numpy as np
from _f4_04 import pulse, running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-3, 3, 12001)
G = X ** 2 - 4
D = pulse(G, 0.5)
R = X > 0
assert round(running(X[R], D[R])[-1], 4) == 0.2515

ALT = ("(a) A parabola against x from minus 3 to 3 that dips to minus 4 at x equals 0 and crosses zero at minus 2 "
       "and 2, marked by dots, with a dashed tangent line at each crossing. (b) Two narrow coloured bumps, one at x "
       "equals minus 2 and one at x equals 2, each about 0.2 high.")


@figure("f4-04-delta-of-g", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def delta_of_g(a, b):
    f = ph.Frame(a, (-3, 3), (-4.5, 5.5), box=(0, 0, 2.3, 1.6))
    f.axes("x", "g", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-4, 0, 4], grid=False, xat=-4.5)
    a.path([f(-3, 0.0), f(3, 0.0)], color="muted", width=style.GRID)
    f.curve((X[::10], G[::10]), color="ink", width=style.CURVE)
    for s in (-1, 1):
        u = np.array([s * 2 - 1.0, s * 2 + 1.0])
        f.curve((u, 4 * s * (u - 2 * s)), color="ink", width=style.CTRL, dash="dashed")
        f.point(2.0 * s, 0.0, r=1.8)
    a.label(f(2.4, 0.9), "\\text{slope } 4", pos="right", size="small")
    a.caption = "the function $g(x) = x^2 - 4$"

    g = ph.Frame(b, (-3, 3), (0, 1.0), box=(0, 0, 2.3, 1.6))
    g.axes("x", "\\delta_\\varepsilon(g)", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    g.curve((X[::6], D[::6]), color="accent", width=style.CURVE)
    b.label(g(2.3, 0.75), "\\text{area } 0.2515", pos="right", size="small")
    b.caption = "the pulse $\\delta_\\varepsilon(g(x))$"
