"""F6, Chapter 2, fig:lik-mass. The likelihood of the position M of a peak from the 12 events of the window.

(a) Each event at m_i gives a Gaussian factor of M with sigma = 2 GeV, drawn about its own mass; the short lines on
the axis are the 12 masses. (b) The sum of the twelve logarithms, minus its maximum: a parabola with its top at
the mean mass, 125.22 GeV.
"""
import math

from _f6_02 import SIGMA, WIN

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MBAR = sum(WIN) / len(WIN)


def lnl(M):
    return -sum((m - M) ** 2 for m in WIN) / (2 * SIGMA ** 2)


TOP = lnl(MBAR)
assert round(MBAR, 2) == 125.22 and round(min(WIN), 2) == 121.56 and round(max(WIN), 2) == 129.91
assert abs(lnl(MBAR + 1) - TOP + 1.5) < 1e-9   # 12 / (2 sigma^2) = 1.5 per GeV squared

ALT = ("Two graphs against the peak position M. (a) From 116 to 135 GeV: twelve bell curves of the same width, "
       "each centred on one event, with short marks on the axis at the 12 masses from 121.6 to 129.9 GeV. "
       "(b) From 122 to 128.5 GeV: an upside-down parabola of the log-likelihood minus its maximum, from minus 8.5 "
       "at 122.8 and 127.6 GeV up to 0, with its top at 125.22 GeV marked by a dot.")


@figure("f6-02-mass-likelihood", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def mass(a, b):
    f = ph.Frame(a, (116, 135), (0, 0.22), box=(0, 0, 2.3, 1.7))
    f.axes("M", "f(m_i \\mid M)", "GeV", "\\text{GeV}^{-1}", xticks=[120, 125, 130, 135],
           yticks=[0, 0.1, 0.2], grid=False, over=0.1)
    for m in WIN:
        f.curve(lambda M, m=m: math.exp(-(m - M) ** 2 / (2 * SIGMA ** 2)) / (SIGMA * math.sqrt(2 * math.pi)),
                116, 135, color="ink", width=style.CTRL, n=120)
        a.segment(f(m, 0), f(m, 0.018), color="accent", width=style.CTRL)
    a.caption = "one factor per event"
    g = ph.Frame(b, (122, 128.5), (-8.5, 0.5), box=(0, 0, 2.3, 1.7))
    g.axes("M", "", "GeV", "", xticks=[122, 124, 126, 128], yticks=[-8, -6, -4, -2, 0], grid=False, over=0.1)
    g.curve(lambda M: lnl(M) - TOP, MBAR - 2.38, MBAR + 2.38, color="accent")
    g.point(MBAR, 0, r=2.1, color="accent")
    b.caption = "$\\ln L(M) - \\ln L(\\hat M)$"
