"""F6, Chapter 4, fig:bay-intervals. Two credible intervals of one posterior, and a limit on a signal.

(a) The posterior of 12 counts with a flat prior, the gamma density of shape 13. The upper bar is the central interval
at 95 percent, 6.92 to 20.96, and the lower bar the interval of highest density, 6.40 to 20.19; the dotted line joins
its ends, where the density has the same height. (b) The posterior of a signal s on a known background of 4.2 after
2 counts, with a flat prior on s >= 0: (s + 4.2)^2 e^-s divided by 4.2^2 + 2 x 4.2 + 2 = 28.04. The shaded area, below
the credible limit 4.14, holds 95 percent; the classical limit 2.10 (dashed) leaves 23.7 percent of the posterior
above it.
"""
import math

import numpy as np

from _f6_04 import gamma_pdf, grid, hpd, logpoisson, quantile

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X, P, DX = grid(lambda m: logpoisson(12, m), 0, 60, 60000)
CEN = (quantile(X, P, DX, 0.025), quantile(X, P, DX, 0.975))
HPD = hpd(X, P, DX, 0.95)
assert [round(v, 2) for v in CEN] == [6.92, 20.96] and [round(v, 2) for v in HPD] == [6.40, 20.19]
NORM = 4.2 ** 2 + 2 * 4.2 + 2


def sig(s):
    """The posterior of the signal after 2 counts on the background 4.2."""
    return (s + 4.2) ** 2 * math.exp(-s) / NORM


def above(s):
    """The probability of the signal above s: the integral of (t + b)^2 e^-t from s, over NORM."""
    return math.exp(-s) * ((s + 4.2) ** 2 + 2 * (s + 4.2) + 2) / NORM


assert abs(above(4.14) - 0.05) < 0.001 and abs(above(2.10) - 0.237) < 0.001

ALT = ("Two graphs. (a) A skewed density of mu from 0 to 30 with its peak near 12. Above it two horizontal bars: the "
       "upper from 6.9 to 21.0, the lower from 6.4 to 20.2. A dotted horizontal line joins the two points of the "
       "curve at 6.4 and 20.2, which stand at the same low height. (b) A density of the signal s from 0 to 10 that "
       "is highest at s = 0, at 0.63, and falls away to the right. The area under it from 0 to 4.14 is shaded, and a "
       "dashed vertical line stands at 2.10.")


def bar(c, f, lo, hi, y, color, cap):
    """A horizontal bar from lo to hi at the height y, with short end marks of half height cap."""
    c.segment(f(lo, y), f(hi, y), color=color, width=style.CTRL)
    for x in (lo, hi):
        c.segment(f(x, y - cap), f(x, y + cap), color=color, width=style.CTRL)


@figure("f6-04-intervals", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def intervals(a, b):
    f = ph.Frame(a, (0, 30), (0, 0.16), box=(0, 0, 2.3, 1.7))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1, 0.15], grid=False,
           over=0.1)
    f.curve(lambda m: float(gamma_pdf(m, 13)), 0.05, 30, color="accent", n=300)
    yh = float(gamma_pdf(HPD[0], 13))
    a.segment(f(HPD[0], yh), f(HPD[1], yh), color="ink", width=style.CTRL, dash="dotted")
    bar(a, f, *CEN, 0.148, "ink", 0.004)
    bar(a, f, *HPD, 0.132, "accent", 0.004)
    a.label(f(21, 0.148), "\\text{central}", pos="right", size="footnotesize")
    a.label(f(20.3, 0.132), "\\text{HPD}", pos="right", size="footnotesize", color="accent")
    a.caption = "$k = 12$"
    g = ph.Frame(b, (0, 10), (0, 0.7), box=(0, 0, 2.3, 1.7))
    g.axes("s", "", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.2, 0.4, 0.6], grid=False, over=0.1)
    xs = np.linspace(0, 4.14, 80)
    b.region([g(0, 0)] + [g(x, sig(x)) for x in xs] + [g(4.14, 0)], color="accent")
    g.curve(sig, 0, 10, color="accent", n=300)
    b.segment(g(2.10, 0), g(2.10, 0.5), color="ink", width=style.CTRL, dash="dashed")
    b.label(g(2.10, 0.5), "2.10", pos="above", size="footnotesize")
    b.label(g(4.14, sig(4.14)), "4.14", pos="above right", size="footnotesize", color="accent")
    b.caption = "$k = 2,\\ b = 4.2$"
