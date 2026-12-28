"""Q2, Chapter 7, fig:agm-lab-line. The measured lines of carbon monoxide divided by l, against l^2, with the fit.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near  # noqa: E402

from _q2_07 import CO  # noqa: E402

DATA = [(l * l, f / l) for l, f in CO]
N = len(DATA)
MX, MY = sum(x for x, _ in DATA) / N, sum(y for _, y in DATA) / N
SLOPE = sum((x - MX) * (y - MY) for x, y in DATA) / sum((x - MX) ** 2 for x, _ in DATA)
FIT = MY - SLOPE * MX
assert N == 14 and near(FIT, 115271.93, 2) and near(-SLOPE, 0.7338, 4)
ALT = ("The frequency divided by l, from 115100 to 115300 megahertz, against l squared from 0 to 200. Fourteen dots lie on a straight red line "
       "that falls from 115272 to 115128. The dots are close together at the left and far apart at the right. A dashed level line "
       "starts at the same place and stays at 115272.")


@figure("q2-07-lab-line", size=(FULL, 2.7), alt=ALT)
def line(c):
    g = ph.Frame(c, (0, 210), (115100, 115300), box=(0, 0, 8.6, 3.8))
    g.axes("l^2", r"\nu/l", "", "MHz", xticks=[0, 50, 100, 150, 200], yticks=[115100, 115150, 115200, 115250, 115300], over=(0.25, 0.35))
    c.segment(g(0, FIT), g(205, FIT), color="ink", width=style.VECTOR, dash="dashed")
    c.segment(g(0, FIT), g(205, FIT + SLOPE * 205), color="accent", width=style.CURVE)
    for x, y in DATA:
        c.point(g(x, y), color="ink", r=2.0)
    c.text(g(130, FIT), "fixed length", pos="above", size="footnotesize", gap=3)
    c.label(g(196, DATA[-1][1]), "l = 14", pos="below left", size="footnotesize", gap=5)
