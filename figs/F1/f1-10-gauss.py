"""F1, Chapter 10, fig:ssm-gauss. The amount per unit length from a point release, eq:ssm-gauss, u/M against x, with
D = 1e-9 m^2/s at 15, 30, 60 and 120 minutes (_f1_10.gauss). A bar in the colour of each curve runs from x = 0 to
x = sigma = sqrt(2 D t) at the height of the curve there.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import D_SMALL, gauss, width

MINUTES = (15, 30, 60, 120)
COLS = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]
XR, YR = (-10, 10), (0, 0.32)


def u_mm(x_mm, t):
    return gauss(x_mm * 1e-3, t, D_SMALL) * 1e-3          # 1/mm


ALT = ("A graph of u over M in units of one over a millimetre, from 0 to 0.3 up, against x in millimetres, from "
       "minus 10 to 10 across. Four bell curves are centred on x = 0, marked 15 min, 30 min, 1 h and 2 h. The curve "
       "of 15 min is the highest and narrowest, with its peak near 0.3; each later curve is lower and wider, and "
       "the curve of 2 h has its peak near 0.1 and spreads to about 10 mm on each side. A short bar in the colour "
       "of each curve runs to the right from the middle to the curve, about 1.3, 1.9, 2.7 and 3.8 mm long.")


@figure("f1-10-gauss", size=(WIDE, 2.7), alt=ALT)
def gauss_fig(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2))
    f.axes(xlabel=r"$x$ (mm)", ylabel=r"$u/M$ (1/mm)", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.1, 0.2, 0.3],
           xticklabels=["-10", "-5", "0", "5", "10"], yticklabels=["0", "0.1", "0.2", "0.3"])
    for m, col, dash in zip(MINUTES, COLS, DASH):
        t = 60 * m
        xs = [XR[0] + (XR[1] - XR[0]) * i / 400 for i in range(401)]
        c.path(f.pts(xs, [u_mm(x, t) for x in xs]), color=col, width=1.0, dash=dash)
        s = width(t, D_SMALL) * 1e3
        h = u_mm(s, t)
        c.path([f(0, h), f(s, h)], color=col, width=1.2)
        lab = f"{m} min" if m < 60 else f"{m // 60} h"
        c.text(f(-s, u_mm(s, t)), lab, pos="left", gap=4, color=col)
