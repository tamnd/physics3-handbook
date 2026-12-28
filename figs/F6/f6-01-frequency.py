"""F6, Chapter 1, fig:prb-frequency. The fraction of passes in a growing number of simulated trials.

Simulated trials, each passing with the probability 0.94 (numpy, seed 20261227). The fraction of passes after n
trials, for n from 10 to 10 000 on a logarithmic axis, with the band 0.94 +- sqrt(0.94 x 0.06 / n).
"""
import math

import numpy as np
from _f6_01 import logticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS = 0.94
N = 10_000
PASS = np.random.default_rng(20261227).random(N) < EPS
FRAC = np.cumsum(PASS) / np.arange(1, N + 1)
NS = np.unique(np.round(np.logspace(1, 4, 300)).astype(int))
# the run stays inside three standard deviations of the band from 10 trials on, and ends near 0.94
assert all(abs(FRAC[n - 1] - EPS) < 3 * math.sqrt(EPS * (1 - EPS) / n) for n in NS)
assert abs(FRAC[-1] - EPS) < 0.005

ALT = ("Simulated data. A graph of the fraction of passes, from 0.85 to 1, against the number of trials, from 10 to "
       "10 000 on a logarithmic axis. A shaded band around a dashed line at 0.94 narrows from left to right. A "
       "jagged curve starts with wide swings and settles inside the band, close to the dashed line.")


def half(n):
    return math.sqrt(EPS * (1 - EPS) / n)


@figure("f6-01-frequency", size=(FULL, 2.3), aspect="auto", alt=ALT)
def frequency(c):
    f = ph.Frame(c, (1, 4), (0.85, 1.0), box=(0, 0, 5.0, 1.8))
    f.axes("n", "k/n", "", "", xticks=[], yticks=[0.85, 0.9, 0.95, 1.0], grid=False, over=0.1)
    logticks(c, f, (10, 100, 1000, 10000), "x")
    xs = np.linspace(1, 4, 121)
    top = [f(x, min(1.0, EPS + half(10 ** x))) for x in xs]
    bot = [f(x, EPS - half(10 ** x)) for x in xs[::-1]]
    c.region(top + bot, color="accent", k=0.85)
    c.segment(f(1, EPS), f(4, EPS), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(4, EPS), "\\varepsilon = 0.94", pos="above left", math=True)
    f.curve(([math.log10(n) for n in NS], [FRAC[n - 1] for n in NS]), color="accent")
