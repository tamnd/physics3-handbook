"""E2, Chapter 7, fig:nse-shot-pulses. A current of single charges that cross at random moments (a Poisson stream from
random.Random with fixed seeds), over 10 ms, in units of its mean. (a) A mean of 10 charges each millisecond: each
charge is a thin mark at its moment, and the steps are the mean current over each millisecond, which scatters by about
30 % (1/sqrt 10; 1.02/sqrt 10 for this seed). (b) A mean of 1000 charges each millisecond: the current, each charge
counted as a square pulse of 0.05 ms, is a steady band near 1; the steps scatter by about 3 % (1.02/sqrt 1000).
"""

import math
import random

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_MS, W_MS, DT = 10.0, 0.05, 0.005          # the record, the pulse and the step of the grid (ms)
NGRID, NW = int(T_MS / DT), int(round(W_MS / DT))


def stream(rate: float, seed: int):
    """Arrival times (ms) of a Poisson stream of `rate` charges each ms over T_MS."""
    rng, t, out = random.Random(seed), 0.0, []
    while True:
        t += rng.expovariate(rate)
        if t >= T_MS:
            return out
        out.append(t)


def current(times, rate: float):
    """The current on the grid, in units of its mean: each charge a pulse of NW steps and height 1/(rate W_MS)."""
    hits = np.zeros(NGRID + NW)
    for t in times:
        hits[int(t / DT)] += 1
    run = np.convolve(hits, np.ones(NW))[:NGRID]
    return run / (rate * W_MS)


def per_ms(times, rate: float):
    counts = np.histogram(times, bins=np.arange(0, T_MS + 0.5, 1.0))[0]
    return counts / rate


CASES = []
for rate, seed in ((10.0, 12), (1000.0, 5)):
    ts = stream(rate, seed)
    m = per_ms(ts, rate)
    CASES.append((ts, current(ts, rate), m))
    rel = float(np.std(m))
    assert abs(rel * math.sqrt(rate) - 1) < 0.05, (rate, rel)
assert float(CASES[0][2].max()) < 2.0 and float(CASES[1][1].max()) < 1.8 and float(CASES[1][1][NW:].min()) > 0.3

ALT = ("Two graphs of a current against time from 0 to 10 milliseconds, both in units of the mean current, on a scale "
       "from 0 to 3. In the first, a mean of 10 charges cross each millisecond: each charge is a thin vertical mark "
       "at the moment it crosses, with uneven gaps between the marks, and a stepped line for the mean over each "
       "millisecond wanders between about 0.6 and 1.5. In the second, a mean of 1000 charges cross each "
       "millisecond: the current is a ragged band that stays near 1, and the stepped line of the mean over each "
       "millisecond stays within a few percent of 1.")

XS = [k * DT for k in range(NGRID)]


def panel(c, ts, cur, m, name, marks):
    f = ph.Frame(c, (0, T_MS), (0, 3), box=(0, 0, 2.3, 1.45))
    f.axes("t", r"I/\bar I", "ms", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3], grid=False)
    if marks:
        for t in ts:
            c.path([f(t, 0), f(t, 2.3)], color="accent", width=style.CTRL)
    else:
        f.curve((XS, list(cur)), color="accent", width=style.CTRL)
    sx, sy = [], []
    for k, v in enumerate(m):
        sx += [k, k + 1]
        sy += [float(v), float(v)]
    f.curve((sx, sy), color="ink", width=style.VECTOR)
    c.label(f(T_MS, 2.8), name, pos="left", size="footnotesize")


@figure("e2-07-shot-pulses", size=(FULL, 1.95), panels=2, share=False, alt=ALT)
def shot_pulses(a, b):
    panel(a, *CASES[0], r"10\ \mathrm{charges\ per\ ms}", True)
    a.caption = "a small current"
    panel(b, *CASES[1], r"1000\ \mathrm{charges\ per\ ms}", False)
    b.caption = "a larger current"
