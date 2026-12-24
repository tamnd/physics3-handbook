"""E3, Chapter 7, fig:ifr-mm-data. The readings of Michelson and Morley (1887), Am. J. Sci. 34, p. 333, from
data/E3/michelson-morley-1887/extract/readings.csv: six sets (noon on 8, 9 and 11 July, evening on 8, 9 and 12 July),
each the mean of six turns, read at the 16 marks of the trough and once more at the first mark (17 places, k = 0 to
16, phi = k 2 pi / 16, the marks 16, 1, 2, ..., 16). One division of the screw is 0.02 fringe.

(a) The six sets as printed, in fringes, against the mark: noon in the first series colour (blue, solid lines,
filled dots), evening in the second (amber, dashed lines, hollow dots); the same in (b).

(b) The mean of the three noon sets and of the three evening sets at each place, each fitted by least squares with
y = a + b k + p cos 2 phi + q sin 2 phi; the creep a + b k is taken away. The points carry error bars equal to the rms
of the residuals, sqrt(sum r^2 / (17 - 4)) = 0.0176 (noon) and 0.0171 (evening) fringe, "about 0.018". The fitted
curves p cos 2 phi + q sin 2 phi have the amplitudes sqrt(p^2 + q^2) = 0.008 (noon) and 0.012 (evening) fringe
(asserted); the dashed curve is the expected swing, 0.20 cos 2 phi. The evening points sit 0.12 of a place to the
right of the noon points so that the error bars do not overlap; nothing is shifted in y.

The fits of the single sets (not drawn) give the creep in one turn 16 b = -0.65, +0.34, -0.36, +0.20, +0.37, -0.25
fringe and A = 0.011, 0.010, 0.017, 0.009, 0.009, 0.031 fringe, as in tbl:ifr-mm-fits (asserted).
"""

import csv
import math
import os

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

DIV = 0.02                                   # fringe per division of the screw
_HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(_HERE, "..", "..", "data", "E3", "michelson-morley-1887", "extract", "readings.csv")

SETS = {}                                    # (session, date) -> 17 readings in fringes
with open(DATA, newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        SETS.setdefault((row["session"], row["date"]), [None] * 17)[int(row["place"])] = DIV * float(row["reading"])
assert len(SETS) == 6 and all(None not in v for v in SETS.values())
NOON = [np.array(v) for (s, _), v in SETS.items() if s == "noon"]
EVE = [np.array(v) for (s, _), v in SETS.items() if s == "evening"]
assert len(NOON) == 3 and len(EVE) == 3

K = np.arange(17.0)
PHI = K * 2 * math.pi / 16
M = np.stack([np.ones(17), K, np.cos(2 * PHI), np.sin(2 * PHI)], axis=1)


def fit(y):
    """The least squares fit a + b k + p cos 2 phi + q sin 2 phi: (a, b, p, q), the rms of the residuals with 13
    degrees of freedom, the amplitude A = sqrt(p^2 + q^2), and the standard errors of p and q."""
    c, *_ = np.linalg.lstsq(M, y, rcond=None)
    r = y - M @ c
    s = math.sqrt(float(r @ r) / (17 - 4))
    cov = s * s * np.linalg.inv(M.T @ M)
    return c, s, math.hypot(c[2], c[3]), math.sqrt(cov[2, 2]), math.sqrt(cov[3, 3])


# the single sets, in the order of the table: noon 8, 9, 11 July, evening 8, 9, 12 July
SINGLE = [fit(y) for y in NOON + EVE]
assert [round(16 * f[0][1], 2) for f in SINGLE] == [-0.65, 0.34, -0.36, 0.20, 0.37, -0.25]
assert [round(f[2], 3) for f in SINGLE] == [0.011, 0.010, 0.017, 0.009, 0.009, 0.031]

MEANS = {"noon": np.mean(NOON, axis=0), "evening": np.mean(EVE, axis=0)}
FITS = {k: fit(v) for k, v in MEANS.items()}
assert round(FITS["noon"][2], 3) == 0.008 and round(FITS["evening"][2], 3) == 0.012
assert round(FITS["noon"][1], 4) == 0.0176 and round(FITS["evening"][1], 4) == 0.0171
assert all(abs(f[1] - 0.018) < 0.0015 for f in FITS.values())
EXPECTED = 0.20

ALT = ("Two graphs of the fringe shift against the mark of the turn, from mark 16 round to mark 16. (a) The six sets of "
       "1887, three near noon and three in the evening. Each set drifts steadily up or down by up to 0.65 fringe in "
       "one turn, and none shows a swing twice in each turn. (b) The noon and evening means after the removal of the "
       "straight drift. The points stay within about 0.02 fringe of zero, with error bars of about 0.018 fringe. The "
       "fitted curves are almost flat, with amplitudes 0.008 and 0.012 fringe. A dashed curve shows the expected "
       "swing of amplitude 0.20 fringe, ten times larger.")

XT = [0, 4, 8, 12, 16]
XTL = ["16", "4", "8", "12", "16"]
BOXW, BOXH = 3.0, 2.0
STYLE = {"noon": dict(color="series1", dash="solid", hollow=False),
         "evening": dict(color="series2", dash="dashed", hollow=True)}


def key(c, x, y, words, st):
    """One line of the key at (x, y): a short line with a dot, then the words."""
    c.segment((x, y), (x + 0.36, y), color=st["color"], width=style.VECTOR, dash=st["dash"])
    c.point((x + 0.18, y), color=st["color"], r=1.6, hollow=st["hollow"])
    c.text((x + 0.42, y), words, pos="right", gap=1)


@figure("e3-07-mm-data", size=(W(1.0), 2.35), panels=2, ratios=(1.0, 1.0), share=True, alt=ALT)
def mm_data(a, b):
    # ------------------------------------------------------------------------------------- (a) as printed
    f = ph.Frame(a, (0, 16), (0, 1.8), box=(0, 0, BOXW, BOXH))
    f.axes("", "", xticks=XT, xticklabels=XTL, yticks=[0, 0.4, 0.8, 1.2, 1.6])
    for sess, sets in (("noon", NOON), ("evening", EVE)):
        st = STYLE[sess]
        for y in sets:
            f.curve((K, y), color=st["color"], width=style.CTRL, dash=st["dash"])
            for k, v in zip(K, y):
                f.point(k, v, color=st["color"], r=1.3, hollow=st["hollow"])
    key(a, 0.25, BOXH + 0.12, "noon", STYLE["noon"])
    key(a, 2.05, BOXH + 0.12, "evening", STYLE["evening"])
    a.text(f(16, 0) + (0.2, 0), "mark", pos="right", gap=2)
    a.text(f(0, 1.8) + (0, 0.25), "shift (fringe)", pos="above", gap=2)
    a.caption = "as printed"
    # ------------------------------------------------------------------------------------- (b) creep removed
    g = ph.Frame(b, (0, 16), (-0.3, 0.3), box=(0, 0, BOXW, BOXH))
    g.axes("", "", xticks=XT, xticklabels=XTL, yticks=[-0.2, -0.1, 0, 0.1, 0.2])
    b.segment(g(0, 0), g(16, 0), color="muted", width=style.CONSTR)
    ks = np.linspace(0, 16, 321)
    g.curve((ks, EXPECTED * np.cos(2 * ks * 2 * math.pi / 16)), color="ink", width=style.CTRL, dash="dashed")
    for sess, dx in (("noon", -0.12), ("evening", 0.12)):
        st = STYLE[sess]
        (a0, b0, p, q), s, amp, _, _ = FITS[sess]
        res = MEANS[sess] - (a0 + b0 * K)
        g.curve((ks, p * np.cos(4 * math.pi * ks / 16) + q * np.sin(4 * math.pi * ks / 16)), color=st["color"],
                width=style.CURVE, dash=st["dash"])
        g.errorbars(K + dx, res, yerr=s, color=st["color"], r=1.4, cap=2.4, hollow=st["hollow"])
    b.text(g(16, EXPECTED), "expected", pos="right", gap=4)
    pe = 0.5 * (FITS["noon"][0][2] + FITS["evening"][0][2])
    b.text(g(16, pe), "fitted", pos="right", gap=8)
    b.text(g(16, -0.3) + (0.2, 0), "mark", pos="right", gap=2)
    b.text(g(0, 0.3) + (0, 0.25), "shift (fringe)", pos="above", gap=2)
    b.caption = "creep removed"
