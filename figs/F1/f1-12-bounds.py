"""F1, Chapter 12, fig:san-bounds. The part |v - c|/c by which the speed of neutrinos differs from c, on one log axis
from 10^-10 to 10^-4: the first claim of OPERA (2.48e-5, opera2011), the corrected result of 2012 ((2.7 +- 4.6)e-6,
opera2012, with its bar reaching down to zero and so off the left of a log axis), and the bound from SN 1987A
(2e-9). The region above the bound is shaded as ruled out.
"""

import math

from phb.figlib import FULL, figure, style, tint

from _f1_01 import log_ticks
from _f1_12 import EPS_2011, EPS_2012, EPS_SN, SIG_2012

ALT = ("A horizontal log axis of the part by which the speed of neutrinos differs from c, from 10 to the minus 10 at "
       "the left to 10 to the minus 4 at the right. A vertical line at 2 times 10 to the minus 9 is marked SN 1987A "
       "bound, and the whole region to the right of it is shaded and marked ruled out. In the top row a dot in the "
       "accent at 2.48 times 10 to the minus 5 is marked OPERA 2011. In the second row a dot at 2.7 times 10 to the "
       "minus 6 is marked OPERA 2012, with a bar that runs from 7.3 times 10 to the minus 6 off the left end of the "
       "axis, since it reaches down to zero.")

X0, X1 = 0.35, 5.0
LO, HI = -10, -4
YA = 0.45                                       # the axis


def x(v):
    return X0 + (math.log10(v) - LO) / (HI - LO) * (X1 - X0)


@figure("f1-12-bounds", size=(FULL, 1.7), alt=ALT)
def bounds(c):
    top = 1.55
    xs = x(EPS_SN)
    c.path([(xs, YA), (X1, YA), (X1, top), (xs, top)], color=None, closed=True, fill=tint("accent", 0.9), layer=0)
    c.path([(xs, YA), (xs, top)], color="ink", width=style.VECTOR)
    c.text((xs, top), "SN 1987A bound", pos="above left", gap=2)
    c.text((X1 - 0.05, top - 0.12), "ruled out", pos="left", color="accent")
    c.path([(X0, YA), (X1 + 0.15, YA)], color="ink", width=style.AXIS, arrow="->")
    vals, labs = log_ticks(LO, HI)
    for v, lab in zip(vals, labs):
        c.tick((x(v), YA), (0, 1))
        c.label((x(v), YA), lab, pos="below", gap=2.6, tick=True)
    c.label((X1 + 0.15, YA), r"|v - c|/c", pos="above left", gap=3)
    y1, y2 = 1.15, 0.8
    c.point((x(EPS_2011), y1), color="accent", r=2.6)
    c.text((x(EPS_2011), y1), "OPERA 2011", pos="left", gap=6)
    hi = EPS_2012 + SIG_2012
    c.path([(X0, y2), (x(hi), y2)], color="ink", width=style.CTRL, arrow="<-")
    c.path([(x(hi), y2 - 0.05), (x(hi), y2 + 0.05)], color="ink", width=style.CTRL)
    c.point((x(EPS_2012), y2), r=2.4)
    c.text((x(EPS_2012), y2), "OPERA 2012", pos="above left", gap=4)
