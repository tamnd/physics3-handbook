"""F1, Chapter 12, fig:san-exr-pendulum (exr:san-pendulum). The period of a pendulum in units of T0 = 2 pi sqrt(L/g)
against the amplitude: the exact period 1/agm(1, cos(theta0/2)) at eight amplitudes (dots, _f1_12.period_ratio),
and the three formulas of the exercise, 1 + theta0^2/16 (solid), 1 - theta0^2/16 (dashed) and 1/sqrt(cos(theta0/2))
(dotted, cut at 3). The light vertical lines mark the limits at 0 and 180 degrees. The figure does not say which
formula is right.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_12 import PEND_ANGLES, period_ratio

ALT = ("A graph of the period in units of T0, from 0 to 3 up, against the amplitude from 0 to 180 degrees across, "
       "with light vertical lines at 0 and 180 degrees. Eight dots of the exact period rise slowly from 1.00 at 10 "
       "degrees to 1.18 at 90 degrees and then steeply to 2.44 at 170 degrees. A solid curve, 1 plus theta0 squared "
       "over 16, rises gently to 1.62 at 180 degrees. A dashed curve, 1 minus theta0 squared over 16, falls to 0.38. "
       "A dotted curve, 1 over the root of cos theta0 over 2, stays near the dots and rises past 3 just before 180 "
       "degrees.")

YMAX = 3.0


def samples(fn, x0=0.0, x1=180.0, n=181):
    out = []
    for i in range(n):
        d = x0 + (x1 - x0) * i / (n - 1)
        y = fn(math.radians(d))
        if y is None or y > YMAX:
            break
        out.append((d, y))
    return out


def inv_root_cos(t):
    cs = math.cos(t / 2)
    return None if cs <= 0 else 1 / math.sqrt(cs)


@figure("f1-12-exr-pendulum", size=(WIDE, 2.7), alt=ALT)
def pendulum(c):
    f = Frame(c, (0.0, 180.0), (0.0, YMAX), (0.45, 0.4, 3.1, 2.45))
    f.axes(xlabel=r"$\theta_0$ (degrees)", ylabel=r"$T/T_0$", xticks=[0, 30, 60, 90, 120, 150, 180],
           yticks=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0], yticklabels=["0.5", "1", "1.5", "2", "2.5", "3"], grid=False)
    f.vline(0)
    f.vline(180)
    f.hline(1.0)
    plus = samples(lambda t: 1 + t * t / 16)
    minus = samples(lambda t: 1 - t * t / 16)
    root = samples(inv_root_cos, 0.0, 179.9, 600)
    c.path([f(x, y) for x, y in plus], color="ink", width=style.VECTOR)
    c.path([f(x, y) for x, y in minus], color="ink", width=style.VECTOR, dash="dashed")
    c.path([f(x, y) for x, y in root], color="ink", width=style.VECTOR, dash="dotted")
    for a in PEND_ANGLES:
        f.mark(a, period_ratio(a), color="accent", r=2.2)
    c.label(f(180, plus[-1][1]), r"1 + \theta_0^{2}/16", pos="right", gap=4)
    c.label(f(180, minus[-1][1]), r"1 - \theta_0^{2}/16", pos="right", gap=4)
    c.label(f(180, YMAX), r"1/\sqrt{\cos(\theta_0/2)}", pos="right", gap=4)
