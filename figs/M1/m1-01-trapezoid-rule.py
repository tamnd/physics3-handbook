"""M1, Chapter 1, fig:trapezoid-rule. Samples of a(t) joined by straight lines; each step is a trapezoid.

The curve a(t) = 2 + 1.2 sin(1.3 t) + 0.3 t (no units: the figure shows the idea) is sampled at t_k = k for k = 0 to 5.
"""

import math

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style


def acc(t):
    return 2 + 1.2 * math.sin(1.3 * t) + 0.3 * t


TK = [0, 1, 2, 3, 4, 5]

ALT = ("A smooth curve of acceleration against time. Six points on the curve at equal steps are joined by straight "
       "lines, and the area under each line down to the time axis is a shaded trapezoid. The times are marked t "
       "nought to t five. The straight lines lie close to the curve.")


@figure("m1-01-trapezoid-rule", size=(WIDE, 2.4), alt=ALT)
def trap(c):
    f = Frame(c, (0, 5.5), (0, 4.6), (0, 0, 8.0, 4.0))
    f.axes(ylabel="a", xlabel="t", xticks=TK, xticklabels=[f"t_{k}" for k in TK], yticks=[], grid=False)
    for i, (t0, t1) in enumerate(zip(TK, TK[1:])):
        c.region([f(t0, 0), f(t1, 0), f(t1, acc(t1)), f(t0, acc(t0))], color="accent",
                 k=0.78 if i % 2 == 0 else 0.86)
        c.segment(f(t1, 0), f(t1, acc(t1)), color="ink", width=style.CONSTR)
    c.curve(f.fn(acc, 0, 5.3), color="muted", width=style.CURVE)
    c.path([f(t, acc(t)) for t in TK], color="accent", width=style.VECTOR)
    for t in TK:
        c.point(f(t, acc(t)), color="ink", r=1.6)
