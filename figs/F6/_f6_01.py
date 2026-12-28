"""F6, Chapter 1, Probability for data: the numbers of the chapter and the helpers of its figures.

The events are those of data/F6/cms-higgs4l/extract/events.csv, the 278 events of four leptons of the CMS open data of
2011 and 2012 (CERN Open Data record 5200, CC0). The functions repeat the Go code of examples/F6/counts, and the
asserts at the end check the values that the text prints.
"""
import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
EVENTS = os.path.join(HERE, "..", "..", "data", "F6", "cms-higgs4l", "extract", "events.csv")


def events():
    """(channel, year, M) of each event, M in GeV."""
    with open(EVENTS, encoding="utf-8") as fh:
        return [(r["channel"], int(r["year"]), float(r["M"])) for r in csv.DictReader(fh)]


EV = events()
LO, HI, W = 70.0, 181.0, 3.0               # GeV: the range of the spectrum and the width of a bin
WIN = (121.0, 130.0)                       # GeV, the window
SIDES = ((103.0, 118.0), (133.0, 148.0))   # GeV, the two sidebands


def count(lo, hi, sel=None):
    return sum(1 for ch, yr, m in EV if lo <= m < hi and (sel is None or sel(ch, yr)))


def bins(lo=LO, hi=HI, w=W):
    n = int(round((hi - lo) / w))
    return [(lo + i * w, count(lo + i * w, lo + (i + 1) * w)) for i in range(n)]


def poisson(k, mu):
    return math.exp(k * math.log(mu) - mu - math.lgamma(k + 1)) if mu > 0 else float(k == 0)


def tail(k, mu):
    """P(k or more | mu), adding the terms from k upward, as Tail in counts.go."""
    return sum(poisson(j, mu) for j in range(k, k + 200))


def binomial(k, n, eps):
    return math.comb(n, k) * eps ** k * (1 - eps) ** (n - k)


def hbar(c, f, x0, x1, n, color="series1", k=0.7):
    """A bar of a histogram from x0 to x1 with the height n, in the frame f."""
    if n > 0:
        c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], color=color, width=style.CTRL, fill=tint(color, k))


def logbar(c, f, x0, x1, p, base, color="series1", k=0.7):
    """A bar from the bottom of a frame in log10 units up to the probability p."""
    if p > 0:
        y0, y1 = base, math.log10(p)
        c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], color=color, width=style.CTRL, fill=tint(color, k))


def logticks(c, f, ticks, axis):
    """Ticks with powers of ten on a logarithmic axis of a frame whose data are log10 values."""
    for t in ticks:
        e = int(round(math.log10(t)))
        lab = "1" if e == 0 else f"10^{{{e}}}"
        if axis == "x":
            p = f(e, f.yr[0])
            c.tick(p, (0, 1))
            c.label(p, lab, pos="below", size="footnotesize", gap=2.6, tick=True)
        else:
            p = f(f.xr[0], e)
            c.tick(p, (1, 0))
            c.label(p, lab, pos="left", size="footnotesize", gap=2.6, tick=True)


N_SIDE = count(*SIDES[0]) + count(*SIDES[1])
W_SIDE = (SIDES[0][1] - SIDES[0][0]) + (SIDES[1][1] - SIDES[1][0])
W_WIN = WIN[1] - WIN[0]
B = N_SIDE * W_WIN / W_SIDE
U_B = math.sqrt(N_SIDE) * W_WIN / W_SIDE
K_WIN = count(*WIN)

# the numbers of the text
assert len(EV) == 278 and count(LO, HI) == 102
assert K_WIN == 12 and count(124, 127) == 7
assert (count(*SIDES[0]), count(*SIDES[1]), W_SIDE) == (3, 11, 30.0)
assert abs(B - 4.2) < 1e-12 and round(U_B, 2) == 1.12
assert round(tail(12, B), 7) == 0.0013739
assert round(tail(12, 2.25), 9) == 4.466e-6 and round(tail(12, 4.5), 7) == 0.0024043
assert round(0.95 ** 4, 4) == 0.8145
assert round(1 - 0.05 ** (1 / 20), 4) == 0.1391
