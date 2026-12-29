"""Q2, Chapter 12, fig:vwk-turning. The wave at a soft turning point and its two WKB pieces.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import airy, near  # noqa: E402


def left(s):
    return math.sin(2 / 3 * (-s) ** 1.5 + math.pi / 4) / math.sqrt(math.pi) / (-s) ** 0.25


def right(s):
    return math.exp(-2 / 3 * s ** 1.5) / 2 / math.sqrt(math.pi) / s ** 0.25


assert max(abs(left(-2 - i / 50) - airy(-2 - i / 50)) for i in range(301)) < 0.02
assert abs(right(1) - airy(1)) < 0.02 and near(airy(-1.02), 0.5357, 1e-3)
ALT = ("A wave against the distance from the turning point, in units of the length l, from minus 8 to 4. The black exact wave swings on the left, "
       "has its last and highest hump of 0.54 near minus 1, and falls to zero on the right. The dashed red wave on the left lies on it up to "
       "about minus 1.5, then shoots up. The dashed red tail on the right shoots up toward zero too. A bar from minus 1 to 0 has the length l.")


@figure("q2-12-turning", size=(FULL, 2.7), alt=ALT)
def turning(c):
    f = ph.Frame(c, (-8, 4), (-0.5, 0.9), box=(0, 0, 9.6, 4.2))
    f.axes(r"(x - x_2)/\ell", r"\psi", xticks=range(-8, 5, 2), yticks=(-0.5, 0, 0.5), over=(0.25, 0.2))
    c.segment(f(0, -0.5), f(0, 0.9), color="ink", width=style.CTRL, dash="dotted")
    c.path([f(-8 + 0.05 * i, airy(-8 + 0.05 * i)) for i in range(241)], color="ink", width=style.CURVE)
    ls = [-8 + 0.02 * i for i in range(400)]
    c.path([f(s, left(s)) for s in ls if left(s) < 0.88], color="accent", width=style.CURVE, dash="dashed")
    rs = [0.01 + 0.02 * i for i in range(200)]
    c.path([f(s, right(s)) for s in rs if right(s) < 0.88], color="accent", width=style.CURVE, dash="dashed")
    c.segment(f(-1, -0.2), f(0, -0.2), color="ink", width=style.CURVE)
    for s in (-1, 0):
        c.segment(f(s, -0.23), f(s, -0.17), color="ink", width=style.VECTOR)
    c.label(f(-0.5, -0.2), r"\ell", pos="below", gap=4)
    c.text(f(-3.3, 0.42), "exact", pos="above")
    c.text(f(1.2, 0.3), "WKB", pos="above right", color="accent", gap=3)
