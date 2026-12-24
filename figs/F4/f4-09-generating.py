"""F4, Chapter 9, fig:lgd-generating. The series of eq:lgd-generating against x, at t = 0.5 and t = 0.8.

The exact 1/(1 - 2 x t + t^2)^(1/2) (accent) and the sums of t^l P_l(x) up to l = 1, 2 and 4 (dashed, the widths 0.8,
0.6 and 0.5). Asserted: at t = 0.5 the sum to l = 4 is within 3.125 %, its error at both x = 1 and x = -1; at
t = 0.8 it is 32.8 % off at x = 1 and at x = -1, and that is its largest error. The sums of (b) are labelled at x = 1.
"""

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-1, 1, 401)
LS = (1, 2, 4)
WIDTHS = (0.8, 0.6, 0.5)


def exact(t):
    return 1 / np.sqrt(1 - 2 * X * t + t * t)


def partial(t, n):
    return sum(t ** l * legendre(l, X) for l in range(n + 1))


ERR5 = np.abs(partial(0.5, 4) / exact(0.5) - 1)
ERR8 = np.abs(partial(0.8, 4) / exact(0.8) - 1)
assert abs(ERR5.max() - 0.03125) < 1e-12 and abs(ERR5[0] - 0.03125) < 1e-12 and abs(ERR5[-1] - 0.03125) < 1e-12
assert round(float(ERR8[0]), 3) == 0.328 and round(float(ERR8[-1]), 3) == 0.328
assert ERR8.max() == max(ERR8[0], ERR8[-1])

ALT = ("The exact function, highlighted, and three dashed partial sums, against x = cos theta from -1 to 1. (a) For "
       "t = 0.5 the exact curve rises from 0.67 at x = -1 to 2 at x = 1; the sums up to l = 1, 2 and 4 come closer "
       "and closer, and the last one is within about 3 percent everywhere. (b) For t = 0.8 the exact curve rises "
       "from 0.56 to 5, steeply near x = 1; the sums end at 1.8, 2.44 and 3.36 at x = 1, all well below it.")


def panel(c, t, ymax, yt, label):
    f = ph.Frame(c, (-1, 1), (0, ymax), box=(0, 0, 2.0, 1.6))
    f.axes("x", "", xticks=[-1, 0, 1], yticks=yt, grid=False, yat=-1)
    for n, w in zip(LS, WIDTHS):
        y = partial(t, n)
        f.curve((X, y), color="ink", width=w, dash="dashed")
        if label:
            c.label(f(1.0, float(y[-1])), f"\\ell \\le {n}", pos="right", size="small", gap=3)
    f.curve((X, exact(t)), color="accent", width=style.CURVE)


@figure("f4-09-generating", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def generating(a, b):
    panel(a, 0.5, 2.2, [0, 1, 2], False)
    a.caption = "$t = 0.5$"
    panel(b, 0.8, 5.2, [0, 1, 2, 3, 4, 5], True)
    b.caption = "$t = 0.8$"
