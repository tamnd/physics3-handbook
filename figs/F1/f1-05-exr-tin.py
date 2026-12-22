"""F1, Chapter 5, fig:bpi-exr-tin. The simulated times to empty a tin with a hole in its bottom from five starting
heights, on log-log axes, with the line of the fit by least squares to the logarithms, for exr:bpi-tin-data.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_05 import H_ICPT, H_SLOPE, TIN

XR, YR = (0.03, 0.3), (40, 200)


def line(h):
    return 10**H_ICPT * h**H_SLOPE


ALT = ("A graph on log axes of the time to empty in seconds, from 40 to 200 up, against the starting height in "
       "metres, from 0.03 to 0.3 across. Five dots at 0.04, 0.08, 0.12, 0.16 and 0.20 metres rise from about 58 to "
       "about 130 seconds and lie on a straight line in the accent marked fit. The words simulated readings are at "
       "the lower right.")


@figure("f1-05-exr-tin", size=(WIDE, 2.5), alt=ALT)
def exr_tin(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.0), logx=True, logy=True)
    f.axes(xlabel=r"$H$ (m)", ylabel=r"$t$ (s)", xticks=[0.03, 0.1, 0.3], yticks=[50, 100, 200],
           xticklabels=["0.03", "0.1", "0.3"], yticklabels=["50", "100", "200"])
    c.path([f(0.035, line(0.035)), f(0.25, line(0.25))], color="accent", width=1.0)
    for h, t in TIN:
        f.mark(h, t, color="ink", r=2.0)
    c.text(f(0.06, line(0.06)), "fit", pos="above left", gap=6, color="accent")
    c.text(f(0.3, 40), "simulated readings", pos="above left", gap=4, color="mutedtext")
