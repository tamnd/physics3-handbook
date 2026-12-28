"""Q2, Chapter 6, fig:cmt-test-function. x psi' and (x psi)' for psi = (1 + 0.6 x) exp(-x^2/2), and their distance.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import near  # noqa: E402


def psi(x):
    return (1 + 0.6 * x) * math.exp(-x * x / 2)


def slope(x):
    return (0.6 - x - 0.6 * x * x) * math.exp(-x * x / 2)


assert near(slope(0.7), (psi(0.7001) - psi(0.6999)) / 0.0002, 6)
ALT = ("Picture a: a lopsided hill with its top at the right of zero and a shallow valley at the far left. Picture b: a dashed "
       "and a solid wavy curve. Red upright marks join them at five places. Picture c: the length of these marks against "
       "the place. It is the hill of picture a again, with five red dots.")
MARKS = (-2.5, -0.8, 0, 0.8, 1.8)


@figure("q2-06-test-function", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def orders(a, b, c):
    for k, p in enumerate((a, b, c)):
        g = ph.Frame(p, (-3.5, 3.5), (-1.4, 1.5), box=(0, 0, 3.4, 2.9))
        g.axes("x", "", "", "", xticks=[-3, 0, 3], yticks=[-1, 0, 1], xat=0, yat=-3.5, over=(0.15, 0.1), grid=False,
               xticklabels=["", "", ""])
        if k == 1:
            g.curve(lambda x: x * slope(x), color="ink", width=style.CURVE, dash="dashed")
            g.curve(lambda x: psi(x) + x * slope(x), color="ink", width=style.CURVE)
            for x in MARKS:
                p.segment(g(x, x * slope(x)), g(x, x * slope(x) + psi(x)), color="accent", width=2.0)
        else:
            g.curve(psi, color="ink" if k == 0 else "accent", width=style.CURVE)
        if k == 2:
            for x in MARKS:
                g.point(x, psi(x), color="accent")
    a.caption, b.caption, c.caption = "the function", "the two orders", "their distance"
