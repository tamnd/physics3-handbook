"""F1, Chapter 5, fig:bpi-lab-loglog. The simulated drain times of lab:bpi-draining-bottles, the mean of three runs,
against the diameter of the hole, on log-log axes, with the line of the fit by least squares to the logarithms. The
dashed line has the slope -2 of the law of Torricelli and passes through the point of the hole of 4 mm.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_05 import D_ICPT, D_SLOPE, LAB_T

XR, YR = (2.5, 8.0), (12, 120)
T4 = dict(LAB_T)[4.0]


def line(d):
    return 10**D_ICPT * d**D_SLOPE


ALT = ("A graph on log axes of the drain time in seconds, from 12 to 120 up, against the diameter of the hole in "
       "millimetres, from 2.5 to 8 across. Four dots at 3, 4, 5 and 6 millimetres fall from about 80 to about 21 "
       "seconds and lie on a straight line in the accent marked fit. A dashed grey line marked slope minus 2 passes "
       "through the dot at 4 millimetres and lies almost on the line of the fit. The words simulated readings are at "
       "the lower left.")


@figure("f1-05-lab-loglog", size=(WIDE, 2.6), alt=ALT)
def lab_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    f.axes(xlabel=r"$d$ (mm)", ylabel=r"$t_\text{d}$ (s)", xticks=[3, 4, 5, 6, 8], yticks=[20, 50, 100],
           xticklabels=["3", "4", "5", "6", "8"], yticklabels=["20", "50", "100"])
    c.path([f(2.7, T4 * (2.7 / 4) ** -2), f(7.5, T4 * (7.5 / 4) ** -2)], color="muted", width=0.8, dash="dashed")
    c.path([f(2.7, line(2.7)), f(7.5, line(7.5))], color="accent", width=1.0)
    for d, t in LAB_T:
        f.mark(d, t, color="ink", r=2.0)
    c.text(f(6, line(6)), "fit", pos="above right", gap=6, color="accent")
    c.text(f(3.2, T4 * (3.2 / 4) ** -2), "slope $-2$", pos="below left", gap=6, color="mutedtext")
    c.text(f(2.5, 12), "simulated readings", pos="above right", gap=4, color="mutedtext")
