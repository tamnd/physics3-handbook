"""F4, Chapter 4, fig:dlt-glass-decay. The decay of the two modes of the glass in the lab.

The simulated amplitudes of the table of sec:dlt-tap-lab: the mode at 880.4 Hz at t = 0.05 to 0.95 s in steps of
0.1 s, and the mode at 2311 Hz at t = 0.05 to 0.55 s in steps of 0.05 s. (a) ln A against t, the first mode as
series1 dots and the second as series2 open circles, with the lines of the least-squares fits, whose slopes are
-2.514 +- 0.022 and -6.784 +- 0.074 per second (asserted); the starting amplitudes e^a are 1.152 and 0.593.
(b) The residuals of the two fits in ln A, with the same marks; their scatter is 0.020 and 0.039.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1 = 0.05 + 0.1 * np.arange(10)
A1 = np.array([1.000, 0.786, 0.635, 0.485, 0.361, 0.290, 0.223, 0.177, 0.133, 0.107])
T2 = 0.05 + 0.05 * np.arange(11)
A2 = np.array([0.414, 0.309, 0.213, 0.154, 0.104, 0.083, 0.052, 0.041, 0.028, 0.020, 0.014])
FITS = [ph.linear_fit(t, np.log(a)) for t, a in ((T1, A1), (T2, A2))]
assert round(FITS[0].slope, 3) == -2.514 and round(FITS[0].slope_err, 3) == 0.022
assert round(FITS[1].slope, 3) == -6.784 and round(FITS[1].slope_err, 3) == 0.074
assert round(math.exp(FITS[0].intercept), 3) == 1.152 and round(math.exp(FITS[1].intercept), 3) == 0.593
RES = [np.log(a) - fit(t) for fit, (t, a) in zip(FITS, ((T1, A1), (T2, A2)), strict=True)]
assert max(float(abs(r).max()) for r in RES) < 0.08

ALT = ("(a) The logarithm of the amplitude against time from 0 to 1 second. Ten dots fall on a straight line from "
       "0 to about minus 2.2; eleven open circles fall on a steeper line from about minus 0.9 at the start to about "
       "minus 4.3 at 0.55 seconds. (b) The residuals of both fits scattered about zero, all within 0.07, with no "
       "trend.")


@figure("f4-04-glass-decay", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def glass_decay(a, b):
    f = ph.Frame(a, (0, 1), (-4.6, 0.4), box=(0, 0, 2.3, 1.6))
    f.axes("t", "\\ln A", xunit="s", xticks=[0, 0.25, 0.5, 0.75, 1], xticklabels=["0", "", "0.5", "", "1"],
           yticks=[-4, -3, -2, -1, 0], grid=False, xat=-4.6)
    g = ph.Frame(b, (0, 1), (-0.1, 0.1), box=(0, 0, 2.3, 1.6))
    g.axes("t", "\\text{residual}", xunit="s", xticks=[0, 0.25, 0.5, 0.75, 1], xticklabels=["0", "", "0.5", "", "1"],
           yticks=[-0.1, -0.05, 0, 0.05, 0.1], yticklabels=["-0.1", "", "0", "", "0.1"], grid=False, xat=-0.1)
    b.path([g(0, 0.0), g(1, 0.0)], color="muted", width=style.GRID)
    for i, (fit, t, amp, r, end) in enumerate(zip(FITS, (T1, T2), (A1, A2), RES, (1.0, 0.6), strict=True)):
        col, hollow = f"series{i + 1}", i == 1
        xs = np.linspace(0, end, 121)
        f.curve((xs, fit(xs)), color=col, width=style.VECTOR, dash=style.SERIES_DASH[i])
        for tk, ak, rk in zip(t, amp, r, strict=True):
            f.point(float(tk), math.log(ak), r=1.8, hollow=hollow, color=col)
            g.point(float(tk), float(rk), r=1.8, hollow=hollow, color=col)
    a.label(f(0.65, -0.9), "880\\ \\mathrm{Hz}", pos="right", size="small")
    a.label(f(0.62, -4.0), "2311\\ \\mathrm{Hz}", pos="right", size="small")
    a.caption = "$\\ln A$ and the fits"
    b.caption = "the residuals"
