"""F1, Chapter 6, fig:smy-lab-loglog. The simulated readings of lab:smy-paper-cases: the mean speed over the last
metre of a drop of 2.0 m against the number n of stacked paper cases, on log-log axes. Each bar is the standard
uncertainty of the mean of five drops. The line in the accent is the fit by least squares to the logarithms of all
five points; the dashed line has the slope 1/2 of quadratic drag and passes through the point of one case.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_06 import LAB_FIT, LAB_PTS

XR, YR = (0.8, 12.0), (0.8, 4.0)
V1 = LAB_PTS[0][1]


def line(n):
    """The speed on the fitted line, v = 10^a n^b."""
    return 10 ** LAB_FIT[2] * n ** LAB_FIT[0]


ALT = ("A graph on log axes of the speed v in metres per second, from 0.8 to 4 up, against the number of cases n, "
       "from 0.8 to 12 across, with ticks at 1, 2, 4, 6 and 9. Five black dots with short vertical bars rise from "
       "about 1.05 at n = 1 to about 3.0 at n = 9 and lie on a straight line in the accent marked fit. A dashed grey "
       "line marked slope 1/2 starts at the first dot and passes a little above the last dot. The words simulated "
       "readings are at the lower right.")


@figure("f1-06-lab-loglog", size=(WIDE, 2.6), alt=ALT)
def lab_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$n$", ylabel=r"$v$ (m/s)", xticks=[1, 2, 4, 6, 9], yticks=[1, 2, 3],
           xticklabels=["1", "2", "4", "6", "9"], yticklabels=["1", "2", "3"])
    c.path([f(0.9, V1 * 0.9**0.5), f(11, V1 * 11**0.5)], color="muted", width=0.8, dash="dashed")
    c.path([f(0.9, line(0.9)), f(11, line(11))], color="accent", width=1.0)
    for n, v, dv in LAB_PTS:
        c.path([f(n, v - dv), f(n, v + dv)], color="ink", width=0.7)
        f.mark(n, v, color="ink", r=2.0)
    c.text(f(2.0, line(2.0)), "fit", pos="below right", gap=6, color="accent")
    c.text(f(5.0, V1 * 5.0**0.5), "slope $1/2$", pos="above left", gap=6, color="mutedtext")
    c.text(f(12, 0.8), "simulated readings", pos="above left", gap=4, color="mutedtext")
