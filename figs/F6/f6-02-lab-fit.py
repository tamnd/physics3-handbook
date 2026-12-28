"""F6, Chapter 2, fig:lik-lab-fit. The fits of the lab drawn over the counts of the CMS events.

(a) The 28 events from 110 to 150 GeV in bins of 2 GeV, and the fitted model times 28 events times 2 GeV: a peak of
sigma 2 GeV at 124.64 GeV holding the fraction 0.253, on a flat background whose level is dashed. (b) The 47 events
of the Z peak in bins of 1 GeV, and the fitted line times 47 events times 1 GeV: the Breit-Wigner of width 2.4955 GeV
smeared by a resolution of 1.5 GeV, with its top at 90.63 GeV. The fits are those of TestCMS in examples/F6/higgs4l;
the bins only draw the data, the fits use each event.
"""
import math

import numpy as np

from _f6_02 import HI, HIG, LO, ZEV, fit, hbar, maximum, peak, zline, zlogl

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M0, S0, _, _ = fit(HIG)
MZ, _ = maximum(lambda M: zlogl(M, 1.5), 86, 95, 0.02)
assert round(M0, 2) == 124.64 and round(S0, 3) == 0.253 and round(MZ, 2) == 90.63
PK = peak(M0)
BG = len(HIG) * 2 * (1 - S0) / (HI - LO)
KH = [sum(1 for m in HIG if LO + 2 * j <= m < LO + 2 * j + 2) for j in range(20)]
KZ = [sum(1 for m in ZEV if 80 + j <= m < 81 + j) for j in range(20)]
assert sum(KH) == 28 and sum(KZ) == 47 and max(KH) <= 6 and max(KZ) <= 9
TOPZ = 47 * float(zline([MZ], MZ, 1.5)[0])
assert round(BG, 2) == 1.05 and 6 < TOPZ < 8

ALT = ("Two histograms with fitted curves. (a) Counts in bins of 2 GeV from 110 to 150 GeV, mostly 0 to 2 a bin, "
       "with a cluster of taller bars near 125 GeV. A dashed horizontal line at about 1 marks the background, and a "
       "curve follows it and rises to a narrow peak of about 3 at 124.6 GeV. (b) Counts in bins of 1 GeV from 80 to "
       "100 GeV, rising to about 8 near 91 GeV. A smooth bell-shaped curve with wide tails follows the bars, with "
       "its top near 7 at 90.6 GeV.")


@figure("f6-02-lab-fit", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def labfit(a, b):
    f = ph.Frame(a, (LO, HI), (0, 6.5), box=(0, 0, 2.3, 1.7))
    f.axes("m_{4\\ell}", "\\text{events}", "GeV", "", xticks=[110, 120, 130, 140, 150], yticks=[0, 2, 4, 6],
           grid=False, over=0.1)
    for j, k in enumerate(KH):
        hbar(a, f, LO + 2 * j, LO + 2 * j + 2, k)
    a.segment(f(LO, BG), f(HI, BG), color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda m: len(HIG) * 2 * (S0 * PK(m) + (1 - S0) / (HI - LO)), LO, HI, color="accent", n=400)
    a.caption = "the peak near 125 GeV"
    g = ph.Frame(b, (80, 100), (0, 10), box=(0, 0, 2.3, 1.7))
    g.axes("m_{4\\ell}", "\\text{events}", "GeV", "", xticks=[80, 85, 90, 95, 100], yticks=[0, 2, 4, 6, 8, 10],
           grid=False, over=0.1)
    for j, k in enumerate(KZ):
        hbar(b, g, 80 + j, 81 + j, k)
    xs = np.linspace(80, 100, 201)
    g.curve((list(xs), list(47 * zline(xs, MZ, 1.5))), color="accent")
    b.caption = "the Z peak"
