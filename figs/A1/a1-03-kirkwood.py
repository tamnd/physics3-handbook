"""A1, Chapter 3, fig:kep-kirkwood. The asteroid belt: the number of numbered asteroids in each bin of 0.01 au of the
semi-major axis a, from 1.8 au to 3.6 au, from data/A1/sbdb-asteroids (the JPL Small-Body Database, 895 910
numbered asteroids on 22 December 2026). The dashed lines are the resonances with Jupiter: an asteroid there goes
around the Sun 3, 5, 7 or 2 times while Jupiter goes around 1, 2, 3 or 1 times. By the third law their semi-major
axes are a_J (q/p)^(2/3), with a_J = 5.2029 au, the mean J2000 orbit of Jupiter: 2.50, 2.82, 2.96 and 3.28 au.
"""

import os

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

HIST = os.path.join(p3.ROOT, "data", "A1", "sbdb-asteroids", "extract", "a-histogram.csv")
ROWS = p3.k.rows(HIST)
LO = np.array([r["a_lo_au"] for r in ROWS])
N = np.array([r["count"] for r in ROWS])
X0, X1 = 1.8, 3.6
SEL = (LO >= X0 - 1e-9) & (LO < X1 - 1e-9)
AJ = p3.A["Jupiter"]
RES = {"3:1": (3, 1), "5:2": (5, 2), "7:3": (7, 3), "2:1": (2, 1)}
AR = {k: AJ * (q / p) ** (2 / 3) for k, (p, q) in RES.items()}

# the numbers of the text
assert [round(AR[k], 2) for k in RES] == [2.50, 2.82, 2.96, 3.28]
TOTAL = 895910
BELT = int(N[(LO >= 2.0 - 1e-9) & (LO < 3.3 - 1e-9)].sum())
assert BELT == 853636 and abs(BELT / TOTAL - 0.953) < 0.0005
ATBIN = {round(a, 2): int(n) for a, n in zip(LO, N)}
assert ATBIN[2.50] == 158 and ATBIN[2.54] == 10051          # the gap of 3:1 against the bins next to it
PEAK = int(N[SEL].max())
assert 12000 < PEAK < 16000, PEAK

ALT = ("A histogram of the number of numbered asteroids in each step of 0.01 astronomical units of the semi-major "
       "axis, from 1.8 to 3.6 au. Most asteroids lie between 2.1 and 3.3 au, in a broad hump with a peak of more than "
       "ten thousand per step. Deep narrow gaps cut the hump at 2.50, 2.82, 2.96 and 3.28 au, each marked by a dashed "
       "line with the ratio of the periods, 3:1, 5:2, 7:3 and 2:1, of a resonance with Jupiter.")


@figure("a1-03-kirkwood", size=(FULL, 2.3), aspect="auto", alt=ALT)
def kirkwood(c):
    top = 16000
    f = ph.Frame(c, (X0, X1), (0, top), box=(0, 0, 4.8, 1.7))
    f.axes("a", "N", "au", "", xticks=[2.0, 2.4, 2.8, 3.2, 3.6], xticklabels=["2.0", "2.4", "2.8", "3.2", "3.6"], yticks=[0, 4000, 8000, 12000],
           yticklabels=["0", "4000", "8000", "12\\,000"], grid=False)
    pts = []
    for a, n in zip(LO[SEL], N[SEL]):
        pts += [f(a, n), f(a + 0.01, n)]
    c.path([f(X0, 0)] + pts + [f(X1, 0)], color="accent", width=0.5, fill="light", closed=True, layer=0)
    for k, a in AR.items():
        c.path([f(a, 0), f(a, top * 0.88)], color="ink", width=0.5, dash="dashed")
        c.text(f(a, top * 0.88), k, pos="above", gap=2)
