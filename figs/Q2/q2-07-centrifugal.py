"""Q2, Chapter 7, fig:agm-centrifugal. Three potentials with the centrifugal barrier.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near  # noqa: E402

LOOK = {0: ("ink", "solid"), 1: ("accent", "solid"), 2: ("accent", "dashed")}
assert near(-2 / 2 + 2 / 4, -0.5, 9) and near(-2 / 6 + 6 / 36, -1 / 6, 9)
ALT = ("Three pictures of the energy against the distance r, each with three curves. a: the curve for l equal to 0 lies on the axis up "
       "to a hard wall. The curves for 1 and 2 fall steeply from the left and are still above zero at the wall. b: the curve for 0 is "
       "half a bowl that starts at zero. The others come down from the left, have their lowest place at some distance and then rise "
       "with the bowl. c: the curve for 0 falls without end towards the centre. The curve for 1 has a trough below zero, and the "
       "curve for 2 a shallow one farther out.")


def cut(f, x0, x1, low, high, n=400):
    pts = [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return [p for p in pts if low <= p[1] <= high]


@figure("q2-07-centrifugal", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def centrifugal(a, b, c):
    for p in (a, b, c):
        p.view(-0.35, 4.35, -0.6, 4.2)

    def draw(p, xr, yr, f, zero=0.0, mark=()):
        g = ph.Frame(p, xr, yr, box=(0, 0, 3.6, 3.5))
        p.arrow(g(0, zero), g(xr[1], zero) + (0.35, 0), color="ink", width=style.AXIS, layer=0)
        p.arrow(g(0, yr[0]), g(0, yr[1]) + (0, 0.3), color="ink", width=style.AXIS, layer=0)
        p.label(g(xr[1], zero) + (0.35, 0), "r", pos="below", size="footnotesize", gap=3)
        p.text(g(0, yr[1]) + (0, 0.3), "energy", pos="right", size="footnotesize", gap=4)
        for l, (col, dash) in LOOK.items():
            pts = cut(lambda x: f(x, l), xr[1] / 400, xr[1], *yr)
            p.path([g(*q) for q in pts], color=col, width=style.CURVE, dash=dash)
        for l, x, y, pos in mark:
            p.label(g(x, y), (f"l = {l}" if l == 0 else str(l)), pos=pos, size="footnotesize", gap=2)
        return g

    g = draw(a, (0, 1.25), (0, 45), lambda x, l: l * (l + 1) / x ** 2 if x <= 1 else 99, mark=((0, 0.5, 0, "below"), (1, 0.33, 14, "below left"), (2, 0.5, 26, "above right")))
    a.segment(g(1, 0), g(1, 45), color="ink", width=style.CURVE)
    for i in range(12):
        y = 45 * i / 12
        a.segment(g(1, y), g(1.07, y + 3), color="muted", width=style.CTRL)
    a.label(g(1, 0), "R", pos="below", size="footnotesize", gap=3)
    draw(b, (0, 3.6), (0, 13), lambda x, l: x * x + l * (l + 1) / x ** 2, mark=((0, 0.95, 0.9, "below right"), (1, 0.6, 5.6, "below left"), (2, 1.2, 6.0, "above right")))
    draw(c, (0, 13), (-1.3, 1.0), lambda x, l: -2 / x + l * (l + 1) / x ** 2, mark=((0, 1.9, -1.12, "right"), (1, 3.4, -0.52, "below right"), (2, 5.0, -0.08, "above right")))
    a.caption, b.caption, c.caption = "a round well", "a spring", "an attraction as $1/r$"
