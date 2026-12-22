"""T1, Chapter 2, fig:gas-wall-force. The force on a small part of a wall against time, in a thin and a dense gas.

A simulation (random.Random(11)): molecules hit at random times, a Poisson process of rate r per unit time; each hit
gives a momentum proportional to the speed across the wall of the molecule that hits, drawn from the distribution of
that speed among the hits (a Rayleigh distribution, normalised to the mean 1), and lasts a time w = 0.08, with a
constant force over that time. The force is shown in units of its mean, r times the mean momentum. (a) r = 6 hits
per unit time: separate spikes. (b) r = 600, 100 times as dense: the force stays close to 1 (dashed line).
Asserted: the highest spike of (a) stays below 10, the mean of each simulated record is within 25 % (a) and 3 % (b) of 1, and the spread of (b) is below 0.2.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TMAX, W, N = 10.0, 0.08, 1000


def record(rate, seed):
    rng = random.Random(seed)
    t, hits = -W, []
    while t < TMAX:
        t += rng.expovariate(rate)
        hits.append((t, math.sqrt(-2 * math.log(1 - rng.random())) / math.sqrt(math.pi / 2)))
    ts = [TMAX * k / N for k in range(N + 1)]
    fs = [sum(i for (h, i) in hits if h <= x < h + W) / (W * rate) for x in ts]
    return ts, fs


TA, FA = record(6.0, 11)
TB, FB = record(600.0, 12)
_ma, _mb = sum(FA) / len(FA), sum(FB) / len(FB)
_sb = math.sqrt(sum((f - _mb) ** 2 for f in FB) / len(FB))
assert max(FA) < 10 and abs(_ma - 1) < 0.25 and abs(_mb - 1) < 0.03 and _sb < 0.2

ALT = ("Two graphs of the force on a small part of a wall, in units of its mean, against time. (a) A thin gas: "
       "separate rectangular spikes of different heights, up to about 9 where two hits overlap, with long gaps of zero force between "
       "them. (b) A gas 100 times as dense: the force wobbles a little about the value 1, shown by a dashed line.")


@figure("t1-02-wall-force", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def wall_force(a, b):
    for c, ts, fs, ymax, cap in ((a, TA, FA, 10, "a thin gas"), (b, TB, FB, 10, "100 times as dense")):
        f = ph.Frame(c, (0, TMAX), (0, ymax), box=(0, 0, 2.2, 1.8))
        f.axes("t", r"F/\bar F", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6, 8, 10], over=0.15)
        f.curve((ts, fs), color="accent", width=style.VECTOR)
        c.path([f(0, 1), f(TMAX, 1)], color="ink", width=style.CTRL, dash="dashed")
        c.caption = cap
