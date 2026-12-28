"""F6, Chapter 2, fig:lik-unbinned. The fit of a peak on a flat background to the 28 events from 110 to 150 GeV.

(a) ln L at the best fraction s for each peak position M, minus its top: largest at 124.64 GeV, and flat at -3.13
where the best s is 0 and the model has no peak. (b) The same fit made to the counts of bins of width w from 110 GeV,
by the Poisson likelihood of each bin, against the unbinned 124.64 GeV. TestCMS of examples/F6/higgs4l gives the
same numbers.
"""
import math

from _f6_02 import HI, HIG, LO, SIGMA, best, fit, logpoisson, maximum

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M0, S0, A0, B0 = fit(HIG)
TOP = best(HIG, M0)[1]
FLAT = sum(math.log(1 / (HI - LO)) for _ in HIG) - TOP
assert round(M0, 2) == 124.64 and round(S0, 3) == 0.253 and round(FLAT, 2) == -3.13


def binned(w, M, s):
    """ln L of the counts of bins of width w from LO, each Poisson with the mean 28 times the area of the bin."""
    r, n = SIGMA * math.sqrt(2), len(HIG)
    cdf = lambda x: math.erf((x - M) / r) / 2
    area, out = cdf(HI) - cdf(LO), 0.0
    for j in range(int(round((HI - LO) / w))):
        a = LO + j * w
        b = min(a + w, HI)
        k = sum(1 for m in HIG if a <= m < b)
        nu = n * (s * (cdf(b) - cdf(a)) / area + (1 - s) * (b - a) / (HI - LO))
        out += logpoisson(k, nu)
    return out


def binfit(w):
    curve = lambda M: maximum(lambda s: binned(w, M, s), 0, 1, 0.05)[1]
    return maximum(curve, LO, HI, 0.25)[0]


WS = [0.5, 1, 2, 4, 5]
MB = [binfit(w) for w in WS]
GO = [124.594, 124.984, 124.793, 123.127, 125.757]
assert all(abs(a - b) < 0.03 for a, b in zip(MB, GO)), MB

ALT = ("Two graphs. (a) The log-likelihood at the best fraction, minus its top, against the peak position M from 110 "
       "to 150 GeV. It is flat at minus 3.1 on both sides, a dashed line marks that level, and near 125 GeV it rises "
       "to a single smooth top at 124.6 GeV, marked by a dot; a small bump near 145 GeV reaches minus 1.7. (b) The "
       "fitted peak position against the width of the bins from 0.5 to 5 GeV, five dots: 124.6, 125.0, 124.8, "
       "123.1 and 125.8 GeV, around a horizontal line at the unbinned 124.6 GeV.")


@figure("f6-02-unbinned", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def unbinned(a, b):
    f = ph.Frame(a, (110, 150), (-4, 0.5), box=(0, 0, 2.3, 1.7))
    f.axes("M", "", "GeV", "", xticks=[110, 120, 130, 140, 150], yticks=[-4, -3, -2, -1, 0], grid=False,
           over=0.1)
    a.segment(f(110, FLAT), f(150, FLAT), color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda M: best(HIG, M)[1] - TOP, 110, 150, color="accent", n=321)
    f.point(M0, 0, r=2.1, color="accent")
    a.caption = "$\\ln L$ at the best $s$, minus its top"
    g = ph.Frame(b, (0, 5.6), (122.5, 126.5), box=(0, 0, 2.3, 1.7))
    g.axes("w", "\\hat M", "GeV", "GeV", xticks=[0, 1, 2, 3, 4, 5], yticks=[123, 124, 125, 126], grid=False,
           over=0.1)
    b.segment(g(0, M0), g(5.6, M0), color="accent", width=style.VECTOR)
    for w, m in zip(WS, MB):
        g.point(w, m, r=2.1, color="ink")
    b.caption = "fits to bins of width $w$"
