"""F2, Chapter 4, fig:dis-dice-sums. The probabilities of the sum of n fair dice, computed exactly by convolution, for
n = 1, 2, 5 and 20, as bars, with the Gaussian of mean 3.5 n and variance 35 n / 12 over the bars for n = 2, 5
and 20. The asserts check the means and variances of the exact distributions.
"""

import math

import numpy as np

from _f2_04 import gauss, hbar, steps

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DIE = np.full(6, 1 / 6)


def sums(n):
    """The probabilities of the sums n, n + 1, ..., 6 n of n fair dice."""
    p = np.array([1.0])
    for _ in range(n):
        p = np.convolve(p, DIE)
    return p


NS = (1, 2, 5, 20)
for _n in NS:
    _p = sums(_n)
    _s = np.arange(_n, 6 * _n + 1)
    assert abs(_p.sum() - 1) < 1e-12 and abs((_p * _s).sum() - 3.5 * _n) < 1e-9
    assert abs((_p * (_s - 3.5 * _n) ** 2).sum() - 35 * _n / 12) < 1e-9

ALT = ("Four bar charts of the probability of the sum of n dice. (a) n = 1: six equal bars at 1 to 6. (b) n = 2: "
       "a triangle of bars from 2 to 12, highest at 7, with a bell curve over it. (c) n = 5: a rounded hump from 5 "
       "to 30, highest at 17 and 18, that the bell curve follows. (d) n = 20: a narrow symmetric hump near 70, on an "
       "axis from 20 to 120, that the bell curve fits.")


@figure("f2-04-dice-sums", size=(FULL, 3.4), panels=4, cols=2, share=False, alt=ALT)
def dice_sums(a, b, c, d):
    spec = ((a, 1, (0.5, 6.5), 0.2, (1, 2, 3, 4, 5, 6), (0, 0.1, 0.2)),
            (b, 2, (1.5, 12.5), 0.2, (2, 7, 12), (0, 0.1, 0.2)),
            (c, 5, (4.5, 30.5), 0.12, (5, 10, 15, 20, 25, 30), (0, 0.05, 0.1)),
            (d, 20, (19.5, 120.5), 0.06, (20, 40, 60, 70, 80, 100, 120), (0, 0.03, 0.06)))
    for cv, n, xr, top, xt, yt in spec:
        f = ph.Frame(cv, xr, (0, top), box=(0, 0, 2.2, 1.15))
        f.axes("S", "", "", "", xticks=xt, yticks=yt, grid=False, over=0.1)
        if n < 20:
            for s, p in zip(range(n, 6 * n + 1), sums(n)):
                hbar(cv, f, s - 0.42, s + 0.42, float(p), color="accent")
        else:
            steps(cv, f, np.arange(n, 6 * n + 2) - 0.5, sums(n), color="accent", k=0.7)
        if n > 1:
            f.curve(lambda x, n=n: gauss(x, 3.5 * n, math.sqrt(35 * n / 12)), xr[0], xr[1], color="ink",
                    width=style.CTRL, dash="dashed")
        cv.caption = {1: "one die", 2: "two dice", 5: "five dice", 20: "twenty dice"}[n]
