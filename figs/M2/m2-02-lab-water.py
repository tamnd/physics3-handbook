"""M2, Chapter 2, fig:dmp-lab-water. The two plots of the simulated run in water (_m2_02_lab). Not a measurement.

(a) ln(A/mm) against t for the 13 turning points, with the straight line that fits best (equal weights): the points
bend, above the line at both ends and below it in the middle. (b) 1000/A in 1/m against t, with the weighted
straight line (errors 1000 SIG/A^2): slope kappa = 4.29 +- 0.08 1/(m s), chi^2 = 12 for 11 degrees of freedom,
the straight line of quadratic drag, @eq:dmp-quadratic-envelope.
"""

import numpy as np
from _m2_02_lab import AW, FIT_WATER, INV_W, LN_WATER, SIG_INV, TW_S

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RES_LN = np.log(AW) - LN_WATER(TW_S)
assert RES_LN[0] > 0 and RES_LN[-1] > 0 and RES_LN[6] < 0
assert INV_W.max() < 120

ALT = ("Simulated readings. (a) A graph of the natural logarithm of the amplitude in millimetres, from 2 to 4.6, "
       "against time in seconds, from 0 to 24. Thirteen dots follow a curve that falls steeply at first and then "
       "flattens. A straight line drawn through them misses most dots: they lie above it at both ends and below "
       "it in the middle. (b) A graph of 1 over the amplitude, in 1 over metres, from 0 to 120, against the same "
       "time. The dots lie on a straight line that rises from about 12 at the start to about 105 at 22 seconds.")


@figure("m2-02-lab-water", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def lab_water(a, b):
    f = ph.Frame(a, (0, 24), (2.0, 4.6), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"\ln(A/\mathrm{mm})", "s", "", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[2, 3, 4], over=0.15)
    f.fit_line(LN_WATER, 0, 23, color="muted", width=style.CTRL)
    for t, x in zip(TW_S, np.log(AW), strict=True):
        f.point(t, x, color="series1", r=1.7)
    a.caption = r"$\ln A$: not straight"
    g = ph.Frame(b, (0, 24), (0, 120), box=(0, 0, 3.0, 2.0))
    g.axes("t", r"1/A", "s", "1/m", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 40, 80, 120], over=0.15)
    g.fit_line(FIT_WATER, 0, 23, color="muted", width=style.CTRL)
    g.errorbars(TW_S, INV_W, yerr=SIG_INV, color="series1", r=1.7)
    b.label(g(10, FIT_WATER(10)), r"\text{slope } \kappa", pos="above left", gap=6)
    b.caption = r"$1/A$: straight"
