"""Q2, Chapter 11, fig:ptb-push. Two levels that are connected by a small term: the scheme, and the levels against the connection.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

def exact(w, s):
    return 0.5 + s * math.sqrt(0.25 + w * w)


assert near(exact(0.3, 1) - 1, 0.083, 1e-3) and near(0.3 ** 2, 0.09, 1e-12)
ALT = ("Picture a: on the left two grey levels at the distance D, on the right two black ones. The lower one has moved down and the "
       "upper one up, each by about W squared over D. Picture b: the levels against W, both in units of D, from 0 to 1. The upper black curve rises "
       "from 1 to 1.62, the lower one falls from 0 to minus 0.62. Red dashed parabolas stay close to them up to W equal to 0.4 "
       "and end at 2 and at minus 1.")


@figure("q2-11-push", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def push(a, b):
    up, down = 3.0 + 0.55, 1.0 - 0.55
    for y0, y1 in ((3.0, up), (1.0, down)):
        a.segment((0, y0), (1.5, y0), color="muted", width=style.CURVE)
        a.segment((1.5, y0), (2.6, y1), color="muted", width=style.CTRL, dash="dashed")
        a.segment((2.6, y0), (4.6, y0), color="muted", width=style.CTRL, dash="dashed")
        a.segment((2.6, y1), (4.1, y1), color="ink", width=style.CURVE)
        a.arrow((4.35, y0), (4.35, y1), color="accent", width=style.VECTOR)
        a.label((4.4, (y0 + y1) / 2), r"\approx\frac{W^2}{D}", pos="right", color="accent", gap=5)
    a.arrow((0.75, 1.05), (0.75, 2.95), color="ink", width=style.CTRL, both=True)
    a.label((0.75, 2.0), "D", pos="right", gap=4)
    a.view(-0.3, 5.9, -0.2, 4.2)
    g = ph.Frame(b, (0, 1), (-1, 2), box=(0, 0, 4.0, 3.4))
    g.axes("W/D", "E/D", "", "", xticks=(0, 0.5, 1), yticks=(-1, 0, 1, 2), over=(0.2, 0.2))
    for s in (1, -1):
        b.path(g.fn(lambda w: exact(w, s)), color="ink", width=style.CURVE)  # noqa: B023
        b.path(g.fn(lambda w: 0.5 + s * (0.5 + w * w)), color="accent", width=style.CURVE, dash="dashed")  # noqa: B023
    a.caption, b.caption = "before and after", "against the connection"
