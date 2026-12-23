"""F1, Chapter 10, fig:ssm-spread. The root mean square distance of the 2000 simulated walkers of fig:ssm-walk after
10, 20, 50, 100, 200, 500 and 1000 steps (_f1_10.RMS), on log-log axes, with the line sqrt(N) of slope 1/2.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import RMS, RMS_N

XR, YR = (5, 2000), (2, 60)

ALT = ("A graph on log axes of the root mean square distance, from 2 to 60 up, against the number of steps N, from "
       "5 to 2000 across, marked simulated, 2000 walkers. Seven dots at 10, 20, 50, 100, 200, 500 and 1000 steps "
       "rise from about 3 to about 31. A straight line in the accent, marked slope 1/2, runs through them.")


@figure("f1-10-spread", size=(WIDE, 2.7), alt=ALT)
def spread(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$N$", ylabel=r"root mean square of $x$", xticks=[10, 100, 1000], yticks=[3, 10, 30],
           xticklabels=["10", "100", "1000"], yticklabels=["3", "10", "30"])
    c.path([f(6, math.sqrt(6)), f(1800, math.sqrt(1800))], color="accent", width=1.0)
    for n, r in zip(RMS_N, RMS):
        f.mark(n, r, r=2.0)
    c.text(f(100, 10), "slope 1/2", pos="above left", gap=8, color="accent")
    c.text(f(5, 60), "simulated, 2000 walkers", pos="below right", gap=6, color="mutedtext")
