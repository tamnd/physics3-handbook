"""F1, Chapter 10, fig:ssm-tubes. The height of water in clean glass tubes of the inner radii 0.05 mm and 0.1 mm
against the time, from the flow of Poiseuille with the weight of the column (_f1_10.rise_height), with the law of
Lucas and Washburn h = sqrt(k t) dashed and the heights of Jurin dotted.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import TUBES, jurin, rise_height, tau_jurin, washburn_k

XR, YR = (0, 120), (0, 40)
COLS = ("series1", "series2")

ALT = ("A graph of the height h in centimetres, from 0 to 40 up, against the time t in seconds, from 0 to 120 across. "
       "Two solid curves rise fast and then level off: the one marked 0.1 mm rises faster at first and levels off "
       "near 15 cm after about 30 s, the one marked 0.05 mm reaches 26 cm at 120 s and comes near 29 cm. Two dotted "
       "level lines mark these heights. Two dashed curves of the same colours rise as the square root of the time and leave the top of "
       "the graph.")


@figure("f1-10-tubes", size=(WIDE, 2.7), alt=ALT)
def tubes(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2))
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$h$ (cm)", xticks=[0, 30, 60, 90, 120], yticks=[0, 10, 20, 30, 40],
           xticklabels=["0", "30", "60", "90", "120"], yticklabels=["0", "10", "20", "30", "40"])
    for r, col, lab in zip(TUBES, COLS, ("0.05 mm", "0.1 mm")):
        hj, tau, k = jurin(r), tau_jurin(r), washburn_k(r)
        ts = [XR[1] * (i / 200) ** 2 for i in range(201)]
        c.path(f.pts(ts, [100 * rise_height(t, hj, tau) for t in ts]), color=col, width=1.0)
        tw = [t for t in ts if 100 * math.sqrt(k * t) <= YR[1]]
        c.path(f.pts(tw, [100 * math.sqrt(k * t) for t in tw]), color=col, width=0.8, dash="dashed")
        f.hline(100 * hj, color=col, width=0.6, dash="dotted")
        c.text(f(XR[1], 100 * hj), lab, pos="above left", gap=3, color=col, halo=True)
