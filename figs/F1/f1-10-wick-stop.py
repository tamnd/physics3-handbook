"""F1, Chapter 10, fig:ssm-wick-stop. The height of the wet front in a strip of paper towel against the time, from
t / tau_J = -x - ln(1 - x) with the made-up values h_J = 12 cm and tau_J = 1150 s (_f1_10.rise_height), with the law
of Lucas and Washburn dashed and h_J dotted.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import PAPER_HJ, PAPER_K, PAPER_TAU, rise_height

XR, YR = (0, 3600), (0, 16)

ALT = ("A graph of the height h of the wet front in centimetres, from 0 to 16 up, against the time t in minutes, "
       "from 0 to 60 across. A solid curve in the accent rises fast at first, reaches about 6 cm after 4 minutes "
       "and comes close to a dotted level line at 12 cm, marked h J, near the end. A dashed curve, marked root "
       "law, follows it at first and then rises above it and leaves the top of the graph after about 17 minutes.")


@figure("f1-10-wick-stop", size=(WIDE, 2.7), alt=ALT)
def wick_stop(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2))
    f.axes(xlabel=r"$t$ (min)", ylabel=r"$h$ (cm)", xticks=[0, 900, 1800, 2700, 3600], yticks=[0, 4, 8, 12, 16],
           xticklabels=["0", "15", "30", "45", "60"], yticklabels=["0", "4", "8", "12", "16"])
    ts = [3600 * (i / 300) ** 2 for i in range(301)]
    c.path(f.pts(ts, [100 * rise_height(t, PAPER_HJ, PAPER_TAU) for t in ts]), color="accent", width=1.0)
    tw = [t for t in ts if 100 * math.sqrt(PAPER_K * t) <= 16]
    c.path(f.pts(tw, [100 * math.sqrt(PAPER_K * t) for t in tw]), color="ink", width=0.8, dash="dashed")
    f.hline(100 * PAPER_HJ, color="muted", width=0.6, dash="dotted")
    c.text(f(3600, 100 * PAPER_HJ), r"$h_\text{J}$", pos="above left", gap=3, color="mutedtext")
    c.text(f(tw[-1], 16), "root law", pos="right", gap=6)
