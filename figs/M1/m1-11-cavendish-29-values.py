"""M1, Chapter 11, fig:cavendish-29-values. The 29 values of the density of the Earth, relative to water, that
Cavendish measured in 1798, in their order (data/M1/cavendish-1798/extract/densities.csv; Cavendish 1798, Stigler
1977). Solid line: the mean, 5.448; band: one standard uncertainty of the mean, s/sqrt(29) = 0.041, on each side.
Dashed: the value of today, 5.513 (3 GM_E / (4 pi G R^3) with the mean radius). After the sixth value Cavendish
changed to a stiffer wire."""

import csv
import math
import os

from _m1_11 import G, GM_E, R_MEAN, Frame

from phb.figlib import WIDE, figure, style

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "..", "data", "M1", "cavendish-1798", "extract", "densities.csv")
with open(CSV) as f:
    ROWS = list(csv.DictReader(f))
VALS = [float(r["density"]) for r in ROWS]
N = len(VALS)
MEAN = sum(VALS) / N
SD = math.sqrt(sum((v - MEAN) ** 2 for v in VALS) / (N - 1))
U = SD / math.sqrt(N)
TODAY = 3 * GM_E / (4 * math.pi * G * R_MEAN ** 3) / 1000
assert N == 29 and sum(int(r["first_wire"]) for r in ROWS) == 6
assert f"{MEAN:.3f}" == "5.448" and f"{U:.3f}" == "0.041" and f"{SD:.2f}" == "0.22" and f"{TODAY:.3f}" == "5.513"

ALT = ("A graph of the 29 values of the density of the Earth, relative to water, from the measurements of Cavendish, "
       "against the number of the measurement. The values scatter between 4.88 and 5.85. A solid line marks their "
       "mean, 5.448, in a narrow band of one uncertainty, 0.041. A dashed line marks the value of today, 5.513, just "
       "above the band. A vertical line after the sixth value marks the change to a stiffer wire. The third value, "
       "4.88, is the lowest.")


@figure("m1-11-cavendish-29-values", size=(WIDE, 2.3), alt=ALT)
def values(c):
    F = Frame(c, (0, 30), (4.8, 6.0), (0, 0, 3.4, 1.9))
    F.axes(xlabel=r"\text{measurement}", ylabel=r"\rho/\rho_\text{water}", xticks=[1, 5, 10, 15, 20, 25, 29],
           yticks=[4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0], yticklabels=["4.8", "5.0", "5.2", "5.4", "5.6", "5.8", "6.0"],
           over=0.25)
    c.region([F(0, MEAN - U), F(30, MEAN - U), F(30, MEAN + U), F(0, MEAN + U)], color="accent", k=0.82)
    c.path([F(0, MEAN), F(30, MEAN)], color="accent", width=style.VECTOR)
    c.path([F(0, TODAY), F(30, TODAY)], color="ink", width=style.VECTOR, dash="dashed")
    c.helper(F(6.5, 4.8), F(6.5, 6.0))
    c.text(F(6.6, 5.98), "stiffer wire", pos="below right", size="small", color="mutedtext")
    for i, v in enumerate(VALS):
        c.point(F(i + 1, v), color="ink", r=2.0)
    c.label(F(3, VALS[2]), r"4.88", pos="right", size="small", gap=4)
    c.label(F(30, MEAN), r"5.448", pos="below left", size="small", color="accent", gap=3)
    c.label(F(30, TODAY), r"5.513", pos="above left", size="small", gap=3)
