"""F6, Chapter 2, Likelihood: the numbers of the chapter and the helpers of its figures.

The events are those of data/F6/cms-higgs4l/extract/events.csv, the 278 events of four leptons of the CMS open data of
2011 and 2012 (CERN Open Data record 5200, CC0). The functions repeat the Go code of examples/F6/likelihood, and the
asserts at the end check the values that the text prints.
"""
import csv
import math
import os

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
