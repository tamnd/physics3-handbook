"""F2, Chapter 3, fig:rep-law-fails. Three ways the 1/sqrt(n) law fails, in simulated readings with sigma = 1.

Each panel shows the root-mean-square error of 2000 means of n readings, for n = 1, 2, 5, 10, ..., 1000, against n
on logarithmic axes, with the line sigma/sqrt(n). (a) A display with a step of 4 sigma: for each set a true value is
drawn uniformly over one step, and each reading is the true value plus a normal error, rounded to the step; the
error of the mean is taken from the true value. The curve levels off at a floor near 0.26 sigma, the part of the
rounding error that the scatter does not average away (asserted). (b) A centre that drifts by sigma/10 from one
reading to the next, the reading k (k = 1, 2, ...) having the centre 0.1 k; the error is taken from the value at the
start, 0. The curve turns up after its lowest point near n = 5. (c) Errors e_k = 0.8 e_(k-1) + 0.6 z_k with z_k
standard normal and e_1 standard normal, so that each error keeps 80 percent of the last and every error has the
variance 1; at n = 100 the curve lies above the line by a factor near 3 (asserted between 2.6 and 3.3; the exact
factor is 2.93). Seeds 20261228, 20261229, 20261230.
"""

import math

import numpy as np

from _f2_03 import logticks

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

NS = (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000)
SETS = 2000
STEP, DRIFT, PHI = 4.0, 0.1, 0.8


def rms(e):
    return float(np.sqrt(np.mean(e ** 2)))


def resolution(rng, n):
    x0 = rng.uniform(0, STEP, (SETS, 1))
    r = STEP * np.round((x0 + rng.normal(0, 1, (SETS, n))) / STEP)
    return rms(r.mean(axis=1) - x0[:, 0])


def drift(rng, n):
    k = np.arange(1, n + 1)
    return rms((DRIFT * k + rng.normal(0, 1, (SETS, n))).mean(axis=1))


def ar1(rng, n):
    e = rng.normal(0, 1, SETS)
    total = e.copy()
    for _ in range(n - 1):
        e = PHI * e + math.sqrt(1 - PHI ** 2) * rng.normal(0, 1, SETS)
        total += e
    return rms(total / n)


CASES = []
for fn, seed in ((resolution, 20261228), (drift, 20261229), (ar1, 20261230)):
    rng = np.random.default_rng(seed)
    CASES.append([fn(rng, n) for n in NS])
RES, DRF, AR = CASES
# (a) the floor: the first harmonic of the rounding error, damped by exp(-2 pi^2 sigma^2/STEP^2), has the RMS 0.262
FLOOR = STEP / math.pi * math.exp(-2 * math.pi ** 2 / STEP ** 2) / math.sqrt(2)
assert round(RES[0], 2) == round(math.sqrt(1 + STEP ** 2 / 12), 2)
assert round(FLOOR, 2) == 0.26 and abs(RES[-1] / FLOOR - 1) < 0.15 and RES[-1] > 5 / math.sqrt(1000)
# (b) turns up: the error grows after its smallest value
assert DRF[-1] > 5 * min(DRF) and NS[DRF.index(min(DRF))] in (2, 5, 10)
# (c) the factor at n = 100, and the exact value
_n = 100
EXACT = math.sqrt(1 + 2 * sum((1 - m / _n) * PHI ** m for m in range(1, _n)))
assert round(EXACT, 2) == 2.93 and 2.6 < AR[NS.index(100)] * math.sqrt(100) < 3.3

ALT = ("Simulated data, in three panels, each a graph on logarithmic axes of the root-mean-square error of the mean, "
       "from 0.01 to 3, against n from 1 to 1000, with dots and a straight line of slope -1/2 for sigma over the "
       "square root of n. (a) Resolution: the dots start above the line, near 1.5, fall more slowly than it, and "
       "level off near 0.26. (b) Drift: the dots follow the line, reach their lowest near n = 5, and then rise past "
       "3 and off the top of the graph. (c) Correlation: the dots lie above the line, "
       "by a factor that grows to near 3.")


@figure("f2-03-law-fails", size=(FULL, 1.8), panels=3, alt=ALT)
def law_fails(*cs):
    names = ("resolution", "drift", "correlation")
    for c, ys, name in zip(cs, CASES, names, strict=True):
        f = ph.Frame(c, (0, 3.1), (-2, math.log10(3)), box=(0, 0, 1.4, 1.3))
        f.axes("n", "", "", "", xticks=[], yticks=[], grid=False, over=0.08)
        logticks(c, f, (1, 10, 100, 1000), "x")
        logticks(c, f, (0.01, 0.1, 1), "y")
        f.curve((np.array([0, 3]), np.array([0, -1.5])), color="accent")
        for n, y in zip(NS, ys, strict=True):
            if math.log10(y) <= math.log10(3):
                f.point(math.log10(n), math.log10(y), r=1.8)
        c.caption = name
