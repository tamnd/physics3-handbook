"""A1, Chapter 11, fig:hub-leavitt. Leavitt's 25 Cepheids of the Small Magellanic Cloud, from Table I of Harvard
Circular 173 (leavitt1912, data/A1/leavitt1912): the photographic magnitude at maximum (filled dots) and at minimum
(hollow dots) against the period, (a) on a linear scale of P, as in her Figure 1, and (b) against log10 P, as in her
Figure 2. The lines are the least-squares fits m = a + b log10 P of leavitt_fit (_a1_11): at maximum
m = 15.56 - 2.02 log10 P (rms 0.26 mag) and at minimum m = 16.77 - 2.05 log10 P (rms 0.28 mag). In (a) the same
lines are curves.

The program checks the numbers of sec:hub-cepheids: 25 stars, periods from 1.25 to 127 days, the slopes of -2.02
and -2.05, and the step in log10 P of 0.50 for one magnitude at maximum.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import leavitt, leavitt_fit

D = leavitt()
P = np.array([r["period_d"] for r in D])
MX = np.array([r["mag_max"] for r in D])
MN = np.array([r["mag_min"] for r in D])
FX, FN = leavitt_fit("mag_max"), leavitt_fit("mag_min")
assert len(D) == 25 and round(P.min(), 2) == 1.25 and P.max() == 127.0
assert round(FX[1], 2) == -2.02 and round(FN[1], 2) == -2.05 and round(FX[0], 2) == 15.56
assert round(FN[0], 2) == 16.77 and round(-1 / FX[1], 2) == 0.50
YR = (17.0, 10.5)

ALT = ("Two graphs of photographic magnitude, 17 at the bottom and 11 at the top, so that brighter is higher. "
       "Each star has a filled dot at its maximum and a hollow dot below it at its minimum. (a) Against the period "
       "in days, from 0 to 130: most dots crowd at short periods below 20 days, between magnitudes 13 and 16.5, "
       "and the few long-period stars sit higher; two curves through the dots rise steeply at short periods and "
       "flatten out. (b) Against the logarithm of the period, from 0 to 2.2: the same dots fall along two "
       "parallel straight lines that rise to the right, the line of the maxima above the line of the minima, "
       "about 1.2 magnitudes apart.")


@figure("a1-11-leavitt", size=(5.3, 2.7), aspect="auto", alt=ALT)
def leavitt_fig(c):
    fa = ph.Frame(c, (0.0, 135.0), YR, box=(0.0, 0.0, 2.25, 2.2))
    fa.axes("P", "m", "d", "", xticks=[0, 40, 80, 120], yticks=[16, 14, 12], grid=False, over=(0.12, 0.1))
    fb = ph.Frame(c, (0.0, 2.3), YR, box=(2.95, 0.0, 5.2, 2.2))
    fb.axes(r"\log_{10} P", "m", "", "", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "0.5", "1", "1.5", "2"],
            yticks=[16, 14, 12], grid=False, over=(0.12, 0.1))
    for fit, col in ((FX, "series1"), (FN, "series2")):
        fa.curve(lambda p, f=fit: f[0] + f[1] * math.log10(p), 1.0, 135.0, color=col, width=style.VECTOR)
        fb.curve(lambda x, f=fit: f[0] + f[1] * x, 0.0, 2.3, color=col, width=style.VECTOR)
    for f, xs in ((fa, P), (fb, np.log10(P))):
        for x, a, b in zip(xs, MX, MN):
            f.point(x, a, color="series1", r=1.3)
            f.point(x, b, color="series2", r=1.3, hollow=True)
    c.text(fb(1.55, 11.1), "maximum", pos="above", color="series1", size="footnotesize")
    c.text(fb(1.95, 13.4), "minimum", pos="below", color="series2", size="footnotesize")
    c.text(fa(0, YR[1]) + (0.05, 0.25), "(a)", pos="right", gap=0)
    c.text(fb(0, YR[1]) + (0.05, 0.25), "(b)", pos="right", gap=0)
