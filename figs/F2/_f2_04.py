"""F2, Chapter 4: the simulated readings and the small helpers that the figures of the chapter share.

The readings are simulated readings, as the text says. One generator with the seed 20261223 draws, in this order:
the 10 000 readings of a phone accelerometer at rest (the centre 9.806 m/s^2, normal noise of 0.0127 m/s^2, the
noise of 1.3 mg at 100 Hz of the BMI160 data sheet); the counts of a Geiger counter far from any source in 600
intervals of 1 s (Poisson, mean 0.5); the counts of the lab away from the jar and on it, 60 intervals of 10 s each
(Poisson, means 5.0 and 18.0). The statistics that the text prints are asserted here to its digits.
"""

import math

import numpy as np

from _f2_03 import hbar, logticks  # noqa: F401  (shared drawing helpers)

from phb.figlib import style, tint

CENTRE = 9.806          # m/s^2
SIG = 0.0127            # m/s^2, 1.3 mg

_RNG = np.random.default_rng(20261223)
ACC = CENTRE + _RNG.normal(0, SIG, 10_000)
OPEN = _RNG.poisson(0.5, 600)
AWAY = _RNG.poisson(5.0, 60)
JAR = _RNG.poisson(18.0, 60)

ACC_MEAN = float(ACC.mean())
ACC_S = float(ACC.std(ddof=1))
BLOCKS = (ACC.reshape(100, 100) > ACC_MEAN + 2 * ACC_S).sum(axis=1)

RUTHERFORD = [57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1]   # intervals with k = 0, 1, ..., 14
RUTH_N = sum(RUTHERFORD)
RUTH_MEAN = sum(k * n for k, n in enumerate(RUTHERFORD)) / RUTH_N


def phi(z):
    """The standard Gaussian density."""
    return math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)


def gauss(x, mu, sigma):
    """The Gaussian density of mean mu and standard deviation sigma."""
    return phi((x - mu) / sigma) / sigma


def Phi(z):
    """The standard Gaussian distribution function."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    """The standard Gaussian quantile: the z with Phi(z) = p, by bisection."""
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if Phi(mid) < p else (lo, mid)
    return 0.5 * (lo + hi)


def steps(c, f, edges, heights, color="muted", k=0.45):
    """A histogram drawn as one outline with a fill, for bins too narrow to draw one by one."""
    pts = [f(edges[0], 0)]
    for j, h in enumerate(heights):
        pts += [f(edges[j], float(h)), f(edges[j + 1], float(h))]
    pts.append(f(edges[-1], 0))
    c.polygon(pts, color=color, width=style.CTRL, fill=tint(color, k))


def poisson(k, mu):
    """The Poisson probability of k events for the mean mu."""
    return math.exp(k * math.log(mu) - mu - math.lgamma(k + 1)) if mu > 0 else float(k == 0)


def ratio(c):
    """The mean, the experimental variance and their ratio of a set of counts."""
    c = np.asarray(c, float)
    return float(c.mean()), float(c.var(ddof=1)), float(c.var(ddof=1) / c.mean())


assert (round(ACC_MEAN, 5), round(ACC_S, 5)) == (9.80582, 0.01275)
_d = np.abs(ACC - ACC_MEAN)
assert (round(100 * float(np.mean(_d < ACC_S)), 1), round(100 * float(np.mean(_d < 2 * ACC_S)), 1)) == (68.2, 95.6)
assert round(100 * float(np.mean(_d < 3 * ACC_S)), 2) == 99.68 and int(np.sum(_d > 3 * ACC_S)) == 32
assert np.bincount(OPEN).tolist() == [357, 196, 42, 4, 1]
assert (int(AWAY.sum()), int(JAR.sum())) == (259, 1061)
assert np.bincount(BLOCKS).tolist() == [13, 21, 29, 23, 8, 6]
assert [round(v, 2) for v in ratio(BLOCKS)] == [2.10, 1.83, 0.87]
assert [round(v, 2) for v in ratio(AWAY)] == [4.32, 4.32, 1.00]
assert [round(v, 2) for v in ratio(JAR)] == [17.68, 22.59, 1.28]
assert (RUTH_N, round(RUTH_MEAN, 4)) == (2608, 3.8715)
assert abs(zq(0.975) - 1.959964) < 1e-6
