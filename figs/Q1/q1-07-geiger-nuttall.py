"""Q1, Chapter 7, fig:dcy-geiger-nuttall. The Geiger-Nuttall rule for the even isotopes of polonium, A = 208 to 218:
the base-ten logarithm of the half-life (NUBASE2020, data/Q1/nubase2020) against 1/sqrt(Q_alpha / MeV), with Q_alpha
from the mass excesses of AME2020 (data/Q1/ame2020) by eq:dcy-q-alpha, and the least-squares line."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import fit_line, rows  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("The vertical axis is the base-ten logarithm of the half-life in seconds, from minus 8 to 9. The horizontal "
       "axis is one over the square root of the Q value in MeV, from 0.32 to 0.45. Six dots labelled Po-212, Po-214, "
       "Po-216, Po-218, Po-210 and Po-208 rise from the lower left to the upper right. A straight fitted line passes "
       "among them; the dots lie within 0.7 of it.")

DELTA = {(int(r["Z"]), int(r["A"])): float(r["mass_excess_keV"]) for r in rows("ame2020", "ame2020")}
HALF = {(int(r["Z"]), int(r["A"])): float(r["half_life_s"]) for r in rows("nubase2020", "nubase2020")}
AS = [208, 210, 212, 214, 216, 218]
Q = [(DELTA[(84, a)] - DELTA[(82, a - 4)] - DELTA[(2, 4)]) / 1000 for a in AS]       # MeV, eq:dcy-q-alpha
X = [1 / math.sqrt(q) for q in Q]
Y = [math.log10(HALF[(84, a)]) for a in AS]
B0, B1 = fit_line(X, Y)
RES = [y - (B0 + B1 * x) for x, y in zip(X, Y, strict=True)]
assert [f"{q:.3f}" for q in Q] == ["5.216", "5.408", "8.954", "7.834", "6.906", "6.115"]
assert f"{B1:.1f}" == "142.0" and f"{B0:.2f}" == "-54.46"
assert max(abs(r) for r in RES) < 0.705 and f"{min(Q):.2f}" == "5.22" and f"{max(Q):.2f}" == "8.95"
assert 0.32 < min(X) and max(X) < 0.45 and -8 < min(Y) and max(Y) < 9


@figure("q1-07-geiger-nuttall", size=(WIDE, 2.6), alt=ALT)
def geiger_nuttall(c):
    g = ph.Frame(c, (0.32, 0.45), (-8, 9), box=(0, 0, 4.2, 2.8))
    g.axes(r"1/\sqrt{Q_\alpha/\mathrm{MeV}}", r"\log_{10}(t_{1/2}/\mathrm{s})", xticks=[0.32, 0.35, 0.38, 0.41, 0.44],
           yticks=[-8, -4, 0, 4, 8])
    g.curve(lambda x: B0 + B1 * x, (-8 - B0) / B1, 0.445, color="series1")
    for a, x, y in zip(AS, X, Y, strict=True):
        g.point(x, y, color="ink", r=1.8)
        c.label(g(x, y), rf"{{}}^{{{a}}}\mathrm{{Po}}", pos="below right" if a in (208, 216, 218) else "above left")
