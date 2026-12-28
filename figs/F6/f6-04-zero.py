"""F6, Chapter 4, fig:bay-zero. The posterior of a Poisson mean after 0 counts, under two priors.

The flat prior gives e^-mu (solid); its 95 percent point is ln 20 = 3.00, the area to the left of it is shaded. The
prior of Jeffreys gives the gamma density of shape 1/2 (dashed), which is infinite at mu = 0 (the curve leaves the
top of the graph) and has its 95 percent point at 3.8415 / 2 = 1.92. The prior flat in ln mu gives no posterior at
all: e^-mu / mu has no finite area.
"""
import math

import numpy as np

from _f6_04 import gamma_pdf, grid, logpoisson, quantile, PRIORS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X, P, DX = grid(lambda mu: logpoisson(0, mu), 0, 20, 1000)
Q_FLAT = quantile(X, P, DX, 0.95)
XS, PS, DXS = grid(lambda s: logpoisson(0, s * s) + PRIORS["jeffreys"](s * s) + math.log(2 * s), 0, math.sqrt(20), 1000)
Q_J = quantile(XS, PS, DXS, 0.95) ** 2
assert round(Q_FLAT, 3) == round(math.log(20), 3) == 2.996 and round(Q_J, 3) == round(3.841459 / 2, 3) == 1.921

ALT = ("A graph of probability density from 0 to 1.5 against the mean mu from 0 to 5. A solid curve falls from 1 at "
       "mu = 0 to almost nothing at 5; the area under it from 0 to 3 is shaded, and a vertical line marks 3.00. A "
       "dashed curve comes down from above the top of the graph near mu = 0, crosses the solid curve near 0.3, and "
       "stays below it; a dashed vertical line marks 1.92.")


@figure("f6-04-zero", size=(FULL, 2.0), aspect="auto", alt=ALT)
def zero(c):
    f = ph.Frame(c, (0, 5), (0, 1.5), box=(0, 0, 4.6, 1.6))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1, 1.5], grid=False,
           over=0.1)
    xs = np.linspace(0, Q_FLAT, 80)
    c.region([f(0, 0)] + [f(x, math.exp(-x)) for x in xs] + [f(Q_FLAT, 0)], color="accent")
    f.curve(lambda m: math.exp(-m), 0, 5, color="accent")
    lo, hi = 1e-4, 1.0  # where the Jeffreys density reaches the top of the graph, 1.5
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gamma_pdf(mid, 0.5) > 1.5 else (lo, mid)
    m0 = hi
    f.curve(lambda m: float(gamma_pdf(m, 0.5)), m0, 5, color="ink", width=style.CTRL, dash="dashed")
    c.segment(f(Q_FLAT, 0), f(Q_FLAT, 0.55), color="accent", width=style.CTRL)
    c.label(f(Q_FLAT, 0.55), "3.00", pos="above", size="footnotesize", color="accent")
    c.segment(f(Q_J, 0), f(Q_J, 0.55), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(Q_J, 0.55), "1.92", pos="above", size="footnotesize")
