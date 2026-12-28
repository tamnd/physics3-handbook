"""F6, Chapter 2, Likelihood: the numbers of the chapter and the helpers of its figures.

The events are those of data/F6/cms-higgs4l/extract/events.csv, the 278 events of four leptons of the CMS open data of
2011 and 2012 (CERN Open Data record 5200, CC0). The functions repeat the Go code of examples/F6/likelihood and
examples/F6/higgs4l, and the asserts at the end check the values that the text prints.
"""
import csv
import math
import os

import numpy as np

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
EVENTS = os.path.join(HERE, "..", "..", "data", "F6", "cms-higgs4l", "extract", "events.csv")


def masses():
    """The mass of four leptons of each event, in GeV, sorted."""
    with open(EVENTS, encoding="utf-8") as fh:
        return sorted(float(r["M"]) for r in csv.DictReader(fh))


MS = masses()
WIN = [m for m in MS if 121 <= m < 130]     # the 12 events of the window of Chapter 1
ZEV = [m for m in MS if 80 <= m < 100]      # the 47 events of the Z peak
GZ = 2.4955                                 # GeV, the full width of the Z [navas2024]
SIGMA = 2.0                                 # GeV, the spread assumed for one event in the window
LO, HI = 110.0, 150.0                       # GeV, the range of the fit of a peak on a flat background
HIG = [m for m in MS if LO <= m < HI]       # its 28 events

# The 20 decay times of the worked example, in microseconds: Times(20, 2.197, PCG(1, 2197)) in likelihood.go,
# rounded to 0.01 as the table of the text prints them.
TIMES = [3.11, 3.79, 0.79, 1.96, 7.49, 2.17, 0.61, 0.61, 2.53, 1.10,
         0.46, 3.73, 1.82, 0.14, 2.82, 1.07, 2.98, 4.91, 2.91, 0.00]


def logpoisson(k, mu):
    return k * math.log(mu) - mu - math.lgamma(k + 1) if mu > 0 else (0.0 if k == 0 else -math.inf)


def score(M, m=ZEV, g=GZ):
    """dlnL/dM for masses m under a Breit-Wigner peak at M of full width g, as PeakScore."""
    return sum(2 * (x - M) / ((x - M) ** 2 + g * g / 4) for x in m)


def dscore(M, m=ZEV, g=GZ):
    return sum(2 * ((x - M) ** 2 - g * g / 4) / ((x - M) ** 2 + g * g / 4) ** 2 for x in m)


def newton(x, n):
    """The first n points of Newton's method on the score, from x."""
    out = [x]
    for _ in range(n):
        x = x - score(x) / dscore(x)
        out.append(x)
    return out


def median(x):
    y, n = sorted(x), len(x)
    return (y[(n - 1) // 2] + y[n // 2]) / 2


def peak(M, sigma=SIGMA, lo=LO, hi=HI):
    """The density of a peak at M: a Gaussian cut at lo and hi and divided by its area there, as Peak."""
    r = sigma * math.sqrt(2)
    c = 1 / (sigma * math.sqrt(2 * math.pi) * (math.erf((hi - M) / r) - math.erf((lo - M) / r)) / 2)
    return lambda m: c * math.exp(-((m - M) / sigma) ** 2 / 2)


def best(ms, M, sigma=SIGMA, lo=LO, hi=HI):
    """The fraction s of the peak that makes ln L largest at M, and ln L there, as Best (here by halving)."""
    pk, u = peak(M, sigma, lo, hi), 1 / (hi - lo)
    g = [max(pk(m), 1e-300) for m in ms]

    def slope(s):
        return sum((gi - u) / (s * gi + (1 - s) * u) for gi in g)

    if slope(0) <= 0:
        s = 0.0
    elif slope(1) >= 0:
        s = 1.0
    else:
        a, b = 0.0, 1.0
        for _ in range(50):
            a, b = ((a + b) / 2, b) if slope((a + b) / 2) > 0 else (a, (a + b) / 2)
        s = (a + b) / 2
    return s, sum(math.log(s * gi + (1 - s) * u) for gi in g)


def maximum(f, lo, hi, step):
    """The x from lo to hi where f is largest, and f there: a grid, then golden sections, as Max."""
    n = int(round((hi - lo) / step))
    x = max((lo + i * step for i in range(n + 1)), key=f)
    a, b, g = max(lo, x - step), min(hi, x + step), (math.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = f(c), f(d)
    while b - a > 1e-9:
        if fc > fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = f(d)
    y = (a + b) / 2
    return (y, f(y)) if f(y) > f(x) else (x, f(x))


def interval(f, top, step, lo, hi):
    """Where f has fallen by 1/2 from its value at top, on each side, as Interval."""
    cut = f(top) - 0.5

    def edge(d, limit):
        a = top
        while a != limit:
            b = a + d * step
            if (b - limit) * d > 0:
                b = limit
            if f(b) < cut:
                for _ in range(50):
                    a, b = ((a + b) / 2, b) if f((a + b) / 2) >= cut else (a, (a + b) / 2)
                return (a + b) / 2
            a = b
        return limit

    return edge(-1, lo), edge(1, hi)


def fit(ms, sigma=SIGMA, lo=LO, hi=HI):
    """The peak position M, its best fraction s and the interval of M, as Fit."""
    curve = lambda M: best(ms, M, sigma, lo, hi)[1]
    M, _ = maximum(curve, lo, hi, 0.25)
    a, b = interval(curve, M, 0.05, lo, hi)
    return M, best(ms, M, sigma, lo, hi)[0], a, b


Z = np.array(ZEV)
Y = np.linspace(-6, 6, 241)                  # Simpson nodes, in standard deviations
W = np.where((np.arange(241) % 2) == 1, 4.0, 2.0)
W[0] = W[-1] = 1.0


def zline(x, M, sd):
    """The density at the masses x (an array) of a Breit-Wigner of full width GZ at M smeared by a Gaussian of sd,
    with the area 1 from 80 to 100 GeV, as Density of Voigt: Simpson's rule over 6 sd on each side."""
    x = np.asarray(x, float)
    if sd == 0:
        line = GZ / (2 * math.pi) / ((x - M) ** 2 + GZ ** 2 / 4)
        return line / ((math.atan(2 * (100 - M) / GZ) - math.atan(2 * (80 - M) / GZ)) / math.pi)
    y = Y * sd
    g = W * np.exp(-Y ** 2 / 2) * (y[1] - y[0]) / 3 / (sd * math.sqrt(2 * math.pi))
    line = (GZ / (2 * math.pi) / ((x[:, None] - M - y[None, :]) ** 2 + GZ ** 2 / 4)) @ g
    area = ((np.arctan(2 * (100 - M - y) / GZ) - np.arctan(2 * (80 - M - y) / GZ)) / math.pi) @ g
    return line / area


def zlogl(M, sd):
    """ln L(M) of the 47 Z events under the smeared line, as LogL of Voigt."""
    return float(np.log(zline(Z, M, sd)).sum())


def hbar(c, f, x0, x1, n, color="ink", k=0.82):
    """A bar of a histogram from x0 to x1 with the height n, in the frame f."""
    if n > 0:
        c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], color=color, width=style.CTRL, fill=tint(color, k))


# the numbers of the text
assert len(MS) == 278 and sum(1 for m in MS if 110 <= m < 150) == 28
assert len(WIN) == 12 and round(sum(WIN) / 12, 2) == 125.22
assert len(ZEV) == 47 and round(median(ZEV), 2) == 90.68
assert round(math.exp(logpoisson(12, 12)), 3) == 0.114
assert abs(sum(TIMES) / 20 - 2.251) < 0.002
assert len(HIG) == 28
assert round(-dscore(newton(90.68, 3)[-1]), 3) == 7.148     # the curvature of the Z peak, sec:lik-intervals
