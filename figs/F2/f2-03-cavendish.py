"""F2, Chapter 3, fig:rep-cavendish. Cavendish's 29 determinations of the mean density of the Earth relative to
water, in his order (data/M1/cavendish-1798/extract/densities.csv; Cavendish 1798, Stigler 1977).

The six made with the first wire are open circles, the other 23 filled. A solid line marks the mean of all 29, 5.448,
with a band of +-s(q_k) = 0.221 and a narrower band of +-s(qbar) = 0.041. A dashed line marks the modern value 5.513.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "..", "data", "M1", "cavendish-1798", "extract", "densities.csv")
with open(CSV) as fh:
    ROWS = list(csv.DictReader(fh))
VALS = [float(r["density"]) for r in ROWS]
FIRST = [r["first_wire"] == "1" for r in ROWS]
N = len(VALS)
MEAN = sum(VALS) / N
S = math.sqrt(sum((v - MEAN) ** 2 for v in VALS) / (N - 1))
U = S / math.sqrt(N)
MODERN = 5.513
assert N == 29 and FIRST == [True] * 6 + [False] * 23
assert (round(MEAN, 5), round(S, 6), round(U, 6)) == (5.44793, 0.220946, 0.041029)
assert min(VALS) == 4.88 and max(VALS) == 5.85

ALT = ("A graph of 29 values of the density of the Earth relative to water, from 4.8 to 6.0, against the number of "
       "the determination, from 1 to 29. The first six are open circles and scatter widely, from 4.88 to 5.61; the "
       "other 23 are filled dots between 5.10 and 5.85. A solid horizontal line at 5.448 lies in a narrow dark band "
       "and a wide light band. A dashed line at 5.513 lies just above the narrow band.")


@figure("f2-03-cavendish", size=(FULL, 2.2), alt=ALT)
def cavendish(c):
    f = ph.Frame(c, (0, 30), (4.8, 6.0), box=(0, 0, 4.4, 1.9))
    f.axes("k", r"\rho/\rho_\mathrm{water}", "", "", xticks=(1, 5, 10, 15, 20, 25, 29),
           yticks=(4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0),
           yticklabels=["4.8", "5.0", "5.2", "5.4", "5.6", "5.8", "6.0"], grid=False, over=0.15)
    c.region([f(0, MEAN - S), f(30, MEAN - S), f(30, MEAN + S), f(0, MEAN + S)], color="accent", k=0.92)
    c.region([f(0, MEAN - U), f(30, MEAN - U), f(30, MEAN + U), f(0, MEAN + U)], color="accent", k=0.7)
    c.segment(f(0, MEAN), f(30, MEAN), color="accent", width=style.VECTOR)
    c.segment(f(0, MODERN), f(30, MODERN), color="ink", width=style.VECTOR, dash="dashed")
    for i, (v, first) in enumerate(zip(VALS, FIRST, strict=True)):
        f.point(i + 1, v, r=2.2, hollow=first)
    c.label(f(30, MEAN), "5.448", pos="below right", color="accent", gap=2)
    c.label(f(30, MODERN), "5.513", pos="above right", gap=2)
    c.label(f(30, MEAN + S), r"+s(q_k)", pos="right", gap=2, color="mutedtext")
    c.label(f(30, MEAN - S), r"-s(q_k)", pos="right", gap=2, color="mutedtext")
    c.label(f(3.5, 4.95), r"\text{first wire}", pos="right", color="mutedtext")
