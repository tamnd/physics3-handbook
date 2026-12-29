"""Q2, Chapter 10, fig:idp-ex-dips. Simulated pairs of two falling clouds, for the exercise idp-dips.

The ratio is 1 +- exp(-(d/l)^2) with l = hbar t/(m s), t = 0.40 s and s = 5.0 um: red rubidium 87 and black potassium 40.
Each point is a simulated count of pairs (Poisson), divided by the 1000 pairs that chance gives there.
"""

import math
import os
import random
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402

HBAR, U = 1.054572e-34, 1.660539e-27


def width(a):
    return HBAR * 0.40 / (a * U * 5.0e-6) * 1e3


assert near(width(86.909), 0.058, 5e-4) and near(width(39.964), 0.127, 5e-4)
R = random.Random(11)
CHANCE = 1000


def count(mean):
    n, t = 0, R.expovariate(1)
    while t < mean:
        n, t = n + 1, t + R.expovariate(1)
    return n


CLOUDS = [(color, s, width(a), [(0.01 * i, count(CHANCE * (1 + s * math.exp(-(0.01 * i / width(a)) ** 2))) / CHANCE) for i in range(1, 40)])
          for color, s, a in (("accent", 1, 86.909), ("ink", -1, 39.964))]
for _, s, w, pts in CLOUDS:   # the width that a reader finds: where the curve passes 1 +- 1/e
    seen = [x for x, y in pts if s * (y - 1) > math.exp(-1)]
    assert near(max(seen), w, 0.012) and len(seen) == round(max(seen) / 0.01), (w, seen)
ALT = ("The ratio against the distance from 0 to 0.4 millimetres. The red points start at 2, pass 1.4 at about 0.06 and stay "
       "at 1 from 0.12 on. The black points start at 0, pass 0.6 at about 0.13 and stay at 1 from 0.25 on.")


@figure("q2-10-ex-dips", size=(0.9 * FULL, 2.7), alt=ALT)
def dips(c):
    g = ph.Frame(c, (0, 0.4), (0, 2), box=(0, 0, 7.4, 3.6))
    g.axes("d", r"\text{pairs}/\text{pairs by chance}", "mm", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4),
           yticks=(0, 0.5, 1, 1.5, 2), over=(0.15, 0.35))
    for color, s, w, pts in CLOUDS:
        g.curve(lambda x, s=s, w=w: 1 + s * math.exp(-(x / w) ** 2), color=color, width=style.AXIS)
        for x, y in pts:
            g.point(x, y, color=color, r=1.9)
