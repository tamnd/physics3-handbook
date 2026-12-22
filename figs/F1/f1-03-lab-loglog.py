"""F1, Chapter 3, fig:dim-lab-loglog. The thinking and the braking distances of the Highway Code
(data/S14/highway-code-stopping) against the speed in m/s, on log-log axes. The thinking distances lie on the line
d = t v with t = 0.671 s, of slope 1. The braking distances lie on the line of the fit by least squares to the
logarithms, of slope 2.008, which the label rounds to 2.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_03 import ICPT, MPH, ROWS, SLOPE, T_THINK

XR, YR = (7, 40), (3, 120)

ALT = ("A graph on log axes of distance in metres, from 3 to 120 up, against speed in metres per second, from 7 to "
       "40 across. Six grey dots marked thinking lie on a straight grey line marked slope 1. Six dots in the accent "
       "marked braking lie on a steeper line in the accent marked slope 2. The braking dots start below the thinking "
       "dots at 9 metres per second, at about the same height, and end far above them at 31 metres per second.")


@figure("f1-03-lab-loglog", size=(WIDE, 2.6), alt=ALT)
def lab_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel="v (m/s)", ylabel="distance (m)", xticks=[10, 20, 40], yticks=[3, 10, 30, 100],
           xticklabels=["10", "20", "40"], yticklabels=["3", "10", "30", "100"])
    c.path([f(7.5, T_THINK * 7.5), f(38, T_THINK * 38)], color="muted", width=0.8)
    c.path([f(7.5, 10 ** (ICPT + SLOPE * 0.875)), f(36, 10 ** ICPT * 36**SLOPE)], color="accent", width=1.0)
    for m, t, b, *_ in ROWS:
        v = m * MPH
        f.mark(v, t, color="mutedtext", r=2.0)
        f.mark(v, b, color="accent", r=2.0)
    c.text(f(30, T_THINK * 30), "thinking, slope 1", pos="below right", gap=4, color="mutedtext")
    c.text(f(16, 10 ** ICPT * 16**SLOPE), "braking, slope 2", pos="above left", gap=5, color="accent")
