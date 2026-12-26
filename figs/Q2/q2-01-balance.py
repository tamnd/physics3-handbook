"""Q2, Chapter 1, fig:wfn-balance. A density cut out of card that balances at its mean. The density is x^2 e^(-x)/2, with
the top at 2 and the mean at 3, both asserted.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A density over the axis x, cut out of card. It rises steeply to its top on the left and falls slowly in a long"
       " tail to the right. A dashed line goes down from the top, marked most probable. To the right of it a pointed "
       "support carries the card from below at the mean value of x.")


def f(x):
    return x * x * math.exp(-x) / 2


H = 0.001
assert abs(sum(k * H * f(k * H) for k in range(40000)) * H - 3) < 1e-3
assert max(range(1, 800), key=lambda k: f(k / 100)) == 200


@figure("q2-01-balance", size=(WIDE, 2.0), alt=ALT)
def balance(c):
    g = ph.Frame(c, (0, 11), (0, 0.3), box=(0, 0, 9.0, 3.2))
    line = [g(k / 20, f(k / 20)) for k in range(0, 201)]
    c.region(line + [g(10, 0)], color="accent", k=0.75)
    g.axes("x", r"|\Psi|^2", "", "", xticks=[], yticks=[])
    g.curve(f, hi=10, n=301, color="accent", width=style.VECTOR)
    c.segment(g(2, 0), g(2, f(2)), color="ink", dash="dashed")
    c.text(g(2, f(2)), "most probable place", pos="above right", size="footnotesize", gap=3)
    p = g(3, 0)
    c.polygon([p, p + (-0.28, -0.55), p + (0.28, -0.55)], fill=tint("series2", 0.5), color="series2")
    c.label(p + (0.28, -0.3), r"\langle x \rangle", pos="right", color="series2", gap=4)
