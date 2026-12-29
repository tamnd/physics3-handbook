"""Q2, Chapter 8, fig:hyd-lab-line. The measured lines of hydrogen against 1/m^2 - 1/n^2, with the line of the theory.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08b import LINES, RH  # noqa: E402

USED = [r for r in LINES if r[0] < 4]
assert all(abs(1e7 / w / (RH * (1 / m ** 2 - 1 / n ** 2)) - 1) < 5e-4 for m, n, w, _, _ in USED)
KIND = {1: "series1", 2: "series2", 3: "series3"}
ALT = ("The wave number in units of a hundred thousand per centimetre against one over m squared minus one over n squared, both axes from 0 to 1. A thin straight line goes from the origin "
       "to 1.1 at the upper right. The points of all measured lines lie on it in three groups: for the lower level 3 close to the origin, for 2 between "
       "0.14 and 0.25, and for 1 between 0.75 and 1.")


@figure("q2-08-lab-line", size=(FULL, 2.7), alt=ALT)
def line(c):
    c.view(-1.1, 9.4, -0.75, 4.3)
    g = ph.Frame(c, (0, 1), (0, 1.15), box=(0, 0, 7.4, 3.8))
    g.axes(r"1/m^2 - 1/n^2", r"(1/\lambda)/(10^5\,\mathrm{cm^{-1}})", "", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1], over=(0.25, 0.3), grid=False)
    c.segment(g(0, 0), g(1.03, 1.03 * RH / 1e5), color="ink", width=0.7)
    for m, n, w, _, _ in USED:
        c.point(g(1 / m ** 2 - 1 / n ** 2, 100 / w), color=KIND[m], r=1.7)
    for m, x in ((1, 0.88), (2, 0.21), (3, 0.08)):
        at = (0.065, 0.24) if m == 3 else (x, x * RH / 1e5)
        c.label(g(*at), f"m = {m}", pos="center" if m == 3 else "below right", size="footnotesize", color=KIND[m], gap=7)
