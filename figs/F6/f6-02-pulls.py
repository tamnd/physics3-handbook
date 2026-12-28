"""F6, Chapter 2, fig:lik-pulls. Simulated experiments like the CMS data: events from 110 to 150 GeV, a quarter of
them in a Gaussian peak of sigma 2 GeV at 125 GeV, each fitted by the unbinned likelihood of sec:lik-binned-unbinned.

(a) The fitted peak positions of 10000 experiments of 28 events, on a logarithmic axis: most lie near 125 GeV, but
about one in ten lies more than 5 GeV away, where the fit has found a chance cluster of the background. (b) The pulls
of 2000 experiments of 112 events, (M_hat - 125) over the side of the interval facing 125, against the standard
Gaussian. The toys of the test TestToys in examples/F6/higgs4l use a different generator; the numbers here agree
with theirs to the spread of the simulation.

The fits here run on arrays: M on a grid of 0.25 GeV, the best s at each M by Newton's method with halving as Best,
the top by a parabola through the three highest points, and the ends of the interval by straight lines between the
points of the grid.
"""
import math

import numpy as np

from _f6_01 import logbar, logticks
from _f6_02 import SIGMA, hbar

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LO, HI, TRUE, FRAC = 110.0, 150.0, 125.0, 0.25
GRID = np.arange(LO, HI + 1e-9, 0.25)
U = 1 / (HI - LO)


def draw(rng, count, n):
    """count experiments of n masses each, as Draw."""
    peak = rng.random((count, n)) < FRAC
    m = np.where(peak, TRUE + SIGMA * rng.standard_normal((count, n)), LO + (HI - LO) * rng.random((count, n)))
    assert ((m >= LO) & (m < HI)).all()
    return m


def curve(m):
    """ln L at the best s for each M of the grid: an array experiments x grid."""
    r = SIGMA * math.sqrt(2)
    out = np.empty((len(m), len(GRID)))
    for j, M in enumerate(GRID):
        c = 1 / (SIGMA * math.sqrt(2 * math.pi) * (math.erf((HI - M) / r) - math.erf((LO - M) / r)) / 2)
        g = np.maximum(c * np.exp(-((m - M) / SIGMA) ** 2 / 2), 1e-300)
        d0 = ((g - U) / U).sum(1)
        d1 = ((g - U) / g).sum(1)
        a, b, s = np.zeros(len(m)), np.ones(len(m)), np.full(len(m), 0.5)
        for _ in range(16):
            q = (g - U) / (s[:, None] * g + (1 - s[:, None]) * U)
            d, dd = q.sum(1), -(q * q).sum(1)
            a, b = np.where(d > 0, s, a), np.where(d > 0, b, s)
            t = s - d / dd
            s = np.where((t > a) & (t < b), t, (a + b) / 2)
        s = np.where(d0 <= 0, 0.0, np.where(d1 >= 0, 1.0, s))
        out[:, j] = np.log(s[:, None] * g + (1 - s[:, None]) * U).sum(1)
    return out


def fits(m):
    """The fitted M and its interval for each experiment, as Fit."""
    l = curve(m)
    k = len(GRID)
    j = np.clip(l.argmax(1), 1, k - 2)
    rows = np.arange(len(m))
    y0, y1, y2 = l[rows, j - 1], l[rows, j], l[rows, j + 1]
    den = y0 - 2 * y1 + y2
    off = np.where(den < 0, 0.5 * (y0 - y2) / np.where(den < 0, den, -1), 0.0)
    off = np.clip(off, -1, 1)
    M = GRID[j] + 0.25 * off
    top = np.maximum(y1 - 0.25 * (y0 - y2) * off, l.max(1))
    cut = top - 0.5
    lo, hi = np.full(len(m), LO), np.full(len(m), HI)
    for i in range(len(m)):
        below = np.nonzero(l[i, :j[i] + 1] < cut[i])[0]
        if len(below):
            p = below[-1]
            lo[i] = GRID[p] + 0.25 * (cut[i] - l[i, p]) / (l[i, p + 1] - l[i, p])
        below = np.nonzero(l[i, j[i]:] < cut[i])[0]
        if len(below):
            p = j[i] + below[0]
            hi[i] = GRID[p] - 0.25 * (cut[i] - l[i, p]) / (l[i, p - 1] - l[i, p])
    return M, lo, hi


def toys(count, n, seed):
    rng = np.random.default_rng(seed)
    out = [fits(draw(rng, 1000 if count >= 1000 else count, n)) for _ in range(max(1, count // 1000))]
    M, lo, hi = (np.concatenate(x) for x in zip(*out))
    with np.errstate(divide="ignore"):     # a fit at the edge of the range can have M on an end of its interval
        pull = np.where(M < TRUE, (M - TRUE) / (hi - M), (M - TRUE) / (M - lo))
    return M, pull, ((lo <= TRUE) & (TRUE <= hi)).mean(), (abs(M - TRUE) > 5).mean()


M28, P28, COV28, LOST28 = toys(10000, 28, 28)
M112, P112, COV112, LOST112 = toys(2000, 112, 112)
# TestToys: median 0.052, quantiles -1.170 and 1.340, coverage 0.584 and lost 0.100 for 28 events;
# mean 0.011, sd 1.046, coverage 0.670 and one lost peak for 112 events
q16, q50, q84 = np.quantile(P28, [0.16, 0.5, 0.84])
assert abs(q50 - 0.05) < 0.06 and abs(q16 + 1.17) < 0.08 and abs(q84 - 1.34) < 0.08, (q16, q50, q84)
assert abs(COV28 - 0.584) < 0.02 and abs(LOST28 - 0.100) < 0.015, (COV28, LOST28)
C112 = P112[abs(P112) < 5]                 # one experiment in 2000 loses the peak, here as in the test
assert len(P112) - len(C112) <= 4 and abs(C112.mean()) < 0.1 and abs(C112.std() - 1) < 0.08, C112.std()
assert abs(COV112 - 0.683) < 0.04, COV112

H28, _ = np.histogram(M28, bins=40, range=(LO, HI))
H112, _ = np.histogram(P112, bins=16, range=(-4, 4))

ALT = ("Two histograms. (a) The fitted peak position of 10000 simulated experiments of 28 events, from 110 to 150 "
       "GeV, on a logarithmic axis from 1 to 10000. A tall narrow peak of a few thousand per bin stands at 125 GeV, "
       "and a low flat floor of about twenty per bin runs across the whole range. (b) The pulls of 2000 experiments "
       "of 112 events, from minus 4 to 4, in bins of one half. The bars follow a bell curve, the standard Gaussian, "
       "with its top near 400 at zero.")


@figure("f6-02-pulls", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def pulls(a, b):
    f = ph.Frame(a, (LO, HI), (0, 4), box=(0, 0, 2.3, 1.7))
    f.axes("\\hat M", "", "GeV", "", xticks=[110, 120, 130, 140, 150], yticks=[], grid=False, over=0.1)
    logticks(a, f, (1, 10, 100, 1000, 10000), "y")
    for i, k in enumerate(H28):
        logbar(a, f, LO + i, LO + i + 1, k, 0, color="ink", k=0.8)
    a.caption = "28 events"
    g = ph.Frame(b, (-4, 4), (0, 460), box=(0, 0, 2.3, 1.7))
    g.axes("", "", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 200, 400], grid=False, over=0.1)
    b.label(g(0, 0), "\\text{pull}", pos="below", gap=13)   # under the numbers: the Vietnamese name is long
    for i, k in enumerate(H112):
        hbar(b, g, -4 + 0.5 * i, -3.5 + 0.5 * i, k)
    g.curve(lambda x: 2000 * 0.5 * math.exp(-x * x / 2) / math.sqrt(2 * math.pi), -4, 4, color="accent")
    b.caption = "112 events"
