"""E1, Chapter 2, fig:efl-can-loglog. Simulated readings of the can meter of lab:efl-can-meter: the angle theta of
the leaf at seven distances r of the balloon, plotted as sin(theta) against r on log-log axes, with error bars for a
reading error of 2 degrees. The readings come from the model sin(theta) = 2 eps0 E^2/(rho_A g) with E = kQ/r^2,
Q = 0.40 microcoulomb and kitchen foil of 0.0432 kg/m^2, with fixed offsets of up to 1.5 degrees, rounded to whole
degrees. The straight line is the least-squares fit of log sin(theta) on log r, slope -3.9."""

import math

import numpy as np

from _e1_02 import Frame, num

from phb.figlib import WIDE, figure

ALT = ("A log-log graph of the sine of the leaf angle against the distance r of the balloon, from 15 to 30 cm. Seven "
       "points with vertical error bars fall from about 0.84 at 16 cm to 0.10 at 28 cm. The error bars are short at "
       "the near points and long at the far points. A straight fitted line of slope -3.9 passes through the points.")

R = np.array([16, 18, 20, 22, 24, 26, 28.0])        # cm
TH = np.array([57, 30, 20, 12, 10, 6, 6.0])         # degrees, read
DTH = 2.0


@figure("e1-02-can-loglog", size=(WIDE, 2.6), alt=ALT)
def loglog(c):
    f = Frame(c, (15, 30), (0.05, 1.2), (0, 0, 6.0, 4.0), logx=True, logy=True)
    xt = [15, 20, 25, 30]
    yt = [0.05, 0.1, 0.2, 0.5, 1.0]
    f.axes(xlabel=r"r\ (\mathrm{cm})", ylabel=r"\sin\theta", xticks=xt, yticks=yt,
           xticklabels=[str(x) for x in xt], yticklabels=[num(y) for y in yt])
    s = np.sin(np.radians(TH))
    p = np.polyfit(np.log10(R), np.log10(s), 1)
    assert abs(p[0] + 3.892) < 0.002
    rr = np.array([15.5, 29.5])
    f.curve(rr, 10 ** np.polyval(p, np.log10(rr)), color="accent", width=1.0)
    for r, t in zip(R, TH):
        lo, hi = math.sin(math.radians(t - DTH)), math.sin(math.radians(t + DTH))
        c.segment(f(r, lo), f(r, hi), color="ink", width=0.5)
        c.tick(f(r, lo), (1, 0), length=2.2)
        c.tick(f(r, hi), (1, 0), length=2.2)
        f.mark(r, math.sin(math.radians(t)))
    c.text(f(25, 10 ** np.polyval(p, math.log10(25))), "fit, slope -3.9", pos="above right", gap=5, color="accent")
