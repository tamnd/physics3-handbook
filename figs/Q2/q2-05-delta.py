"""Q2, Chapter 5, fig:brk-delta. Three boxes with the area 1, and the narrowest one times a smooth curve.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

WIDTHS = (1.0, 0.5, 0.2)
assert near(math.sin(0.5) / 0.5, 0.9589, 4) and near(math.sin(0.05) / 0.05, 0.9996, 4)


def smooth(x):
    return 0.95 + 0.45 * math.sin(1.8 * x)


ALT = ("Picture a: three boxes around zero on one axis. The widest is 1 wide and 1 high, the next one half wide and 2 "
       "high, the narrowest, in red, is 0.2 wide and 5 high. Picture b: a smooth black curve near the height 1, and a "
       "narrow red column around zero, nearly 5 high, whose top leans a little.")


@figure("q2-05-delta", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def delta(a, b):
    f, g = [ph.Frame(c, (-1, 1), (0, 5.6), box=(0, 0, 4.2, 3.0)) for c in (a, b)]
    for i, h in enumerate(WIDTHS):
        box = [f(-h / 2, 0), f(h / 2, 0), f(h / 2, 1 / h), f(-h / 2, 1 / h)]
        a.region(box, color="accent" if i == 2 else "muted", k=(0.9, 0.75, 0.6)[i], edge="ink")
    n = 20
    b.region([g(-0.1, 0), g(0.1, 0)] + [g(0.1 - 0.2 * i / n, 5 * smooth(0.1 - 0.2 * i / n)) for i in range(n + 1)],
             color="accent", k=0.6, edge="ink")
    g.curve(smooth, n=60, color="ink")
    for h, name in ((f, ""), (g, "")):
        h.axes("x", name, "", "", xticks=[-1, 0, 1], yticks=[0, 1, 2, 3, 4, 5], over=(0.12, 0.1))
    a.caption, b.caption = "three boxes with the area 1", "the box times a curve"
