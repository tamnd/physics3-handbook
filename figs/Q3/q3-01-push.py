"""Q3, Chapter 1, fig:sym-push. A bell moved by b = 1 with its derivatives. The derivatives of exp(-x^2/2) are Hermite polynomials times
the bell, so the terms of the series are He_n(x) b^n/n! times the bell.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near  # noqa: E402

B = 1.0


def bell(x):
    return math.exp(-x * x / 2)


def series(x, last):
    old, new, total, power = 0.0, 1.0, 1.0, 1.0
    for n in range(1, last + 1):
        old, new = new, x * new - (n - 1) * old
        power *= B / n
        total += power * new
    return total * bell(x)


for n, y in ((0, 1), (2, 0.5), (4, 0.625), (6, 0.6042), (8, 0.6068)):
    assert near(series(0, n), y, 4)
assert near(bell(-1), 0.6065, 4) and near(series(1.3, 30), bell(0.3), 6)
ALT = ("Two pictures of curves against x from minus 4 to 5. In both a filled bell stands around 0 and a dashed bell of the same shape around 1. Picture a: a solid "
       "curve has a peak of 1.34 at 0.6, higher than the dashed bell, and dips below zero left of minus 1. Picture b: a thin curve is near "
       "the dashed bell between minus 0.5 and 1 and differs from it at the sides. A strong curve lies on the dashed bell nearly everywhere.")


@figure("q3-01-push", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def push(a, b):
    for c, words in ((a, "one step"), (b, "more terms")):
        f = ph.Frame(c, (-4, 5), (-0.4, 1.4), box=(0, 0, 4.6, 2.5))
        c.region([f(-4, 0)] + [f(-4 + i / 20, bell(-4 + i / 20)) for i in range(181)] + [f(5, 0)], color="light", k=0.35, edge=None)
        f.axes("x", r"\psi", xticks=range(-4, 6, 2), yticks=[0, 0.5, 1], grid=False)
        c.segment(f(-4, 0), f(5, 0), color="muted", width=style.AXIS)
        if c is a:
            f.curve(lambda x: series(x, 1), n=200, color="accent")
        else:
            f.curve(lambda x: series(x, 2), n=200, color="ink", width=style.AXIS)
            f.curve(lambda x: series(x, 6), n=200, color="accent")
        f.curve(lambda x: bell(x - B), n=200, color="ink", dash="dashed")
        c.caption = words
