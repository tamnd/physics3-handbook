"""M2, Chapter 1, fig:sho-energy-time. K, U and E = K + U against time over two periods, and x for the timing.

U = E cos^2(2 pi t/T) and K = E sin^2(2 pi t/T) for a motion let go from x = A at t = 0. Each swings between 0 and E
with the period T/2, twice the frequency of x.
"""

import math

from _m2_01 import DASH, KIN, POT, X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Top: a graph of energy against time from 0 to 2 periods. A dashed horizontal line at E is the total. The "
       "potential energy U starts at E, falls to zero at a quarter period and rises to E again at half a period. The "
       "kinetic energy K is its mirror image, starting at zero. Each repeats twice in each period. Bottom: a thin "
       "cosine for the position x on the same time axis, with one crest at 0, T and 2T.")


@figure("m2-01-energy-time", size=(FULL, 2.6), alt=ALT)
def energy_time(c):
    f = ph.Frame(c, (0, 2), (0, 1.25), box=(0, 1.1, 6.4, 3.4))
    f.axes("t", "", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "T/2", "T", "3T/2", "2T"], yticks=[0, 1],
           yticklabels=["0", "E"])
    f.curve(lambda t: 1.0, 0, 2, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda t: math.cos(2 * math.pi * t) ** 2, 0, 2, color=POT, dash=DASH[POT])
    f.curve(lambda t: math.sin(2 * math.pi * t) ** 2, 0, 2, color=KIN, dash=DASH[KIN])
    c.label(f(2, 1.0), "E", pos="right", gap=3)
    c.label(f(0.0, 1.0), "U", pos="above right", color=POT, gap=2)
    c.label(f(0.25, 1.0), "K", pos="above", color=KIN, gap=2)
    g = ph.Frame(c, (0, 2), (-1, 1), box=(0, 0, 6.4, 0.6))
    c.segment(g(0, 0), g(2, 0), color="muted", width=style.CONSTR)
    g.curve(lambda t: math.cos(2 * math.pi * t), 0, 2, color=X, width=style.VECTOR)
    c.label(g(2, 0), "x", pos="right", color=X, gap=3)
