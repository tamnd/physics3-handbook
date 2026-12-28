"""F6, Chapter 1, fig:prb-binomial. The binomial distribution of the passes of 20 trials, for eps = 0.5 and 0.9.

Computed from the formula. Each panel marks the mean n eps with a dashed line and one standard deviation
sqrt(n eps (1 - eps)) on each side of it with a bracket.
"""
import math

from _f6_01 import binomial, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 20
for _e in (0.5, 0.9):
    assert abs(sum(binomial(k, N, _e) for k in range(N + 1)) - 1) < 1e-12
assert round(binomial(10, 20, 0.5), 3) == 0.176 and round(binomial(18, 20, 0.9), 3) == 0.285
assert round(math.sqrt(20 * 0.5 * 0.5), 2) == 2.24 and round(math.sqrt(20 * 0.9 * 0.1), 2) == 1.34

ALT = ("Two bar charts of probability, from 0 to 0.3, against the number of passes k, from 0 to 20. (a) Efficiency "
       "0.5: a symmetric hump of bars centred on 10, highest there near 0.18. (b) Efficiency 0.9: a narrower group "
       "of bars piled against the right end, highest at 18 near 0.29, with a bar at 20 near 0.12. In each panel a "
       "dashed vertical line marks the mean, 10 and 18, and a bracket above it spans one standard deviation on each "
       "side.")


@figure("f6-01-binomial", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def binom(a, b):
    for cv, eps in ((a, 0.5), (b, 0.9)):
        f = ph.Frame(cv, (-0.8, 20.8), (0, 0.32), box=(0, 0, 2.3, 1.7))
        f.axes("k", "", "", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.1, 0.2, 0.3], grid=False, over=0.1)
        for k in range(N + 1):
            hbar(cv, f, k - 0.38, k + 0.38, binomial(k, N, eps), color="accent", k=0.6)
        m, s = N * eps, math.sqrt(N * eps * (1 - eps))
        cv.segment(f(m, 0), f(m, 0.3), color="ink", width=style.CTRL, dash="dashed")
        cv.segment(f(m - s, 0.3), f(m + s, 0.3), color="ink", width=style.CTRL)
        for x in (m - s, m + s):
            cv.segment(f(x, 0.29), f(x, 0.31), color="ink", width=style.CTRL)
        cv.caption = f"$\\varepsilon = {eps}$"
