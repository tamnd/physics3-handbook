"""F2, Chapter 7, fig:cov-clouds. Clouds of correlated errors (sec:cov-covariance).

Four panels of 400 simulated pairs (delta_1, delta_2), each error with the standard deviation 1, drawn as
delta_1 = g_1 and delta_2 = r g_1 + sqrt(1 - r^2) g_2 from two independent normal numbers g_1, g_2. The seeds (SEEDS) were picked
from the first that give a typical cloud: every point within 3.5 of the origin and 38 to 41 percent inside the
ellipse. The panels have r = -0.8, 0, 0.5 and r(L_1, L_2) = 0.930 of the tape (_f2_07.R_L). The dashed ellipse is
the set where the quadratic form of the inverse correlation matrix is 1: semi-axes sqrt(1 + r) along the diagonal and
sqrt(1 - r) across it. It holds the fraction 1 - exp(-1/2) = 39.3 percent of a normal pair; the asserts check that
each simulated cloud has between 37 and 42 percent of its points inside, and that every point lies in the frame.
"""

import math
import random

import numpy as np

from _f2_07 import R_L

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import MARK

RS = (-0.8, 0.0, 0.5, R_L)
LABS = ("-0.8", "0", "0.5", f"{R_L:.2f}")
assert LABS[3] == "0.93"
N, LIM = 400, 3.6
SEEDS = (20261406, 20261415, 20261413, 20261416)


def cloud(k, r):
    g = random.Random(SEEDS[k])
    xs, ys = [], []
    for _ in range(N):
        g1, g2 = g.gauss(0, 1), g.gauss(0, 1)
        xs.append(g1)
        ys.append(r * g1 + math.sqrt(1 - r * r) * g2)
    return np.array(xs), np.array(ys)


CLOUDS = [cloud(k, r) for k, r in enumerate(RS)]
for (xs, ys), r in zip(CLOUDS, RS):
    q = (xs ** 2 - 2 * r * xs * ys + ys ** 2) / (1 - r * r)
    assert 0.37 < np.mean(q <= 1) < 0.42, (r, np.mean(q <= 1))
    assert np.abs(xs).max() < 3.5 and np.abs(ys).max() < 3.5

ALT = ("Four square scatter plots of delta 2 against delta 1, each axis from -3.6 to 3.6 with ticks at -3, 0 and 3, "
       "each with 400 grey dots and a dashed coloured ellipse about the origin. (a) r = -0.8: the cloud and the ellipse run down "
       "to the right. (b) r = 0: a round cloud and a circle. (c) r = 0.5: an oval tilted up to the right. "
       "(d) r = 0.93: a narrow oval along the rising diagonal.")


@figure("f2-07-clouds", size=(FULL, 1.75), panels=4, share=True, alt=ALT)
def clouds(*cs):
    for c, (xs, ys), r, lab in zip(cs, CLOUDS, RS, LABS):
        f = ph.Frame(c, (-LIM, LIM), (-LIM, LIM), box=(0, 0, 2, 2))
        f.axes(r"\delta_1", r"\delta_2", "", "", xticks=(-3, 0, 3), yticks=(-3, 0, 3), grid=False, over=0.1)
        for x, y in zip(xs, ys):
            c.point(f(x, y), color="muted", r=0.6)
        k = f.kx
        ph.ellipse(c, f(0, 0), k * math.sqrt(1 + r), k * math.sqrt(1 - r), 45, color="accent", width=style.CURVE,
                   dash="dashed", layer=MARK)     # over the dots
        c.caption = f"$r = {lab}$"
