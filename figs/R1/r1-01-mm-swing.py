"""R1, Chapter 1, fig:gal-mm-swing. The readings of Michelson and Morley (1887) [@michelson1887] against the mark of
the turn, from data/E3/michelson-morley-1887/extract/readings.csv: six sets, each the mean of six turns, read at the
16 marks and once more at the first (17 places, k = 0 to 16, phi = k 2 pi / 16, the marks 16, 1, ..., 16). One
division of the screw is 0.02 fringe.

The three noon sets and the three evening sets are averaged place by place. Each mean is fitted by least squares with
a + b k + p cos 2 phi + q sin 2 phi, as in E3, Chapter 7 (fig:ifr-mm-data), and the straight creep a + b k is taken
away; least squares is linear, so this is the mean of the sets with their own creep taken away. The fitted
amplitudes are 0.008 (noon) and 0.012 (evening) fringe, as sec:gal-michelson-morley says (asserted). Noon: filled
dots of series1; evening: hollow dots of series2. The dashed curve is the swing amp(29.8) cos 2 phi = 0.20 fringe and
the solid one amp(9.4) cos 2 phi = 0.02 fringe (amp of _r1_01). The phase of the curves is not known; they start at
mark 16 as in E3.
"""

import csv
import math
import os

import numpy as np

from _r1_01 import amp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DIV = 0.02                                   # fringe per division of the screw
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/E3/michelson-morley-1887", "extract", "readings.csv")

SETS: dict = {}                              # (session, date) -> 17 readings in fringes
with open(DATA, newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        SETS.setdefault((row["session"], row["date"]), [None] * 17)[int(row["place"])] = DIV * float(row["reading"])
assert len(SETS) == 6 and all(None not in v for v in SETS.values())

K = np.arange(17.0)
PHI = K * 2 * math.pi / 16
M = np.stack([np.ones(17), K, np.cos(2 * PHI), np.sin(2 * PHI)], axis=1)


def fit(y):
    """The least squares fit a + b k + p cos 2 phi + q sin 2 phi: the coefficients and the amplitude."""
    c, *_ = np.linalg.lstsq(M, y, rcond=None)
    return c, math.hypot(c[2], c[3])


MEANS = {s: np.mean([np.array(v) for (t, _), v in SETS.items() if t == s], axis=0) for s in ("noon", "evening")}
FITS = {s: fit(y) for s, y in MEANS.items()}
RES = {s: MEANS[s] - (FITS[s][0][0] + FITS[s][0][1] * K) for s in MEANS}
assert round(FITS["noon"][1], 3) == 0.008 and round(FITS["evening"][1], 3) == 0.012
# the readings stay within a few hundredths of zero
assert max(abs(v) for r in RES.values() for v in r) < 0.05
A_ORBIT, A_BOUND = amp(29.8), amp(9.4)
assert round(A_ORBIT, 2) == 0.20 and round(A_BOUND, 2) == 0.02

ALT = ("A graph of the shift of the fringes, from minus 0.25 to 0.25 fringe, against the mark of the turn, from "
       "mark 16 round to mark 16. A dashed curve rises to 0.20 and falls to minus 0.20 twice in the turn: the swing "
       "for 29.8 kilometres per second. A solid curve swings by only 0.02: the swing for 9.4 kilometres per second. "
       "Filled dots for the noon readings and open circles for the evening readings scatter within a few hundredths "
       "of zero, close to the solid curve and far inside the dashed one.")

XT = [0, 2, 4, 6, 8, 10, 12, 14, 16]
XTL = ["16", "2", "4", "6", "8", "10", "12", "14", "16"]
BOXW, BOXH = 4.0, 2.2


@figure("r1-01-mm-swing", size=(FULL, 2.7), alt=ALT)
def mm_swing(c):
    f = ph.Frame(c, (0, 16), (-0.25, 0.25), box=(0, 0, BOXW, BOXH))
    f.axes("", "", xticks=XT, xticklabels=XTL, yticks=[-0.2, -0.1, 0, 0.1, 0.2], xat=-0.25)
    c.segment(f(0, 0), f(16, 0), color="muted", width=style.CONSTR)
    ks = np.linspace(0, 16, 321)
    f.curve((ks, A_ORBIT * np.cos(4 * math.pi * ks / 16)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((ks, A_BOUND * np.cos(4 * math.pi * ks / 16)), color="ink", width=style.CURVE)
    for k, v in zip(K, RES["noon"]):
        f.point(k - 0.1, v, color="series1", r=1.7)
    for k, v in zip(K, RES["evening"]):
        f.point(k + 0.1, v, color="series2", r=1.7, hollow=True)
    c.label(f(16, A_ORBIT), r"29.8\ \mathrm{km/s}", pos="right", gap=4)
    c.label(f(16, -0.03), r"9.4\ \mathrm{km/s}", pos="right", gap=4)
    # the key, above the box
    c.point(f(0.6, 0.25) + (0, 0.25), color="series1", r=1.7)
    c.text(f(0.6, 0.25) + (0.08, 0.25), "noon", pos="right", gap=1)
    c.point(f(3.4, 0.25) + (0, 0.25), color="series2", r=1.7, hollow=True)
    c.text(f(3.4, 0.25) + (0.08, 0.25), "evening", pos="right", gap=1)
    c.text(f(16, -0.25) + (0.3, 0), "mark", pos="right", gap=2)
    c.text(f(0, 0.25) + (-0.1, 0.55), "shift (fringe)", pos="right", gap=2)
