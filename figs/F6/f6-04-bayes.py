"""F6, Chapter 4, fig:bay-bayes. Bayes' theorem for a Poisson mean: the prior times the likelihood is the posterior.

The prior is what a first run of the same length taught, if it saw 8 counts and started from a flat prior: the gamma
density of shape 9 (dashed). The likelihood is P(12 | mu) of a second run with 12 counts (thin); as a function of mu
its area is 1, so it is drawn as it is. The posterior is the gamma density of shape 21 and rate 2 (solid): mean 10.5,
standard deviation 2.29, narrower than both and between them. The evidence, the area under prior times likelihood,
is C(20, 8) / 2^21 = 0.060.
"""
import math

import numpy as np

from _f6_04 import gamma_pdf, grid, logpoisson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X, P, DX = grid(lambda mu: logpoisson(8, mu) + logpoisson(12, mu), 0, 40, 4000)
assert abs((X * P).sum() * DX - 10.5) < 1e-4
EVID = math.comb(20, 8) / 2 ** 21
MU = np.linspace(0.01, 40, 400)
assert round(EVID, 3) == 0.060 and abs((gamma_pdf(MU, 9) * np.exp([logpoisson(12, m) for m in MU])).sum()
                                       * (MU[1] - MU[0]) - EVID) < 1e-4

ALT = ("A graph of probability density from 0 to 0.2 against the mean mu from 0 to 30. A dashed curve, the prior, "
       "peaks at 8 with a height of 0.14. A thin curve, the likelihood of 12 counts, peaks at 12 with a height of "
       "0.11. A solid curve, the posterior, peaks between them near 10, higher, at 0.17, and narrower than both.")


@figure("f6-04-bayes", size=(FULL, 2.1), aspect="auto", alt=ALT)
def bayes(c):
    f = ph.Frame(c, (0, 30), (0, 0.2), box=(0, 0, 4.6, 1.7))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 0.1, 0.2],
           grid=False, over=0.1)
    f.curve(lambda m: float(gamma_pdf(m, 9)), 0.01, 30, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda m: math.exp(logpoisson(12, m)), 0.01, 30, color="ink", width=style.CTRL)
    f.curve(lambda m: float(gamma_pdf(m, 21, 2)), 0.01, 30, color="accent")
    c.label(f(6.2, 0.137), "\\text{prior}", pos="left", size="footnotesize")
    c.label(f(16.6, 0.085), "\\text{likelihood}", pos="right", size="footnotesize")
    c.label(f(11.6, 0.165), "\\text{posterior}", pos="right", size="footnotesize", color="accent")
