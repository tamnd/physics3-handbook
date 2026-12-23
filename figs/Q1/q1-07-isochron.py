"""Q1, Chapter 7, fig:dcy-isochron. The lead isochron of meteorites from Table 1 of Patterson (1956),
data/Q1/patterson1956: lead-207/lead-204 against lead-206/lead-204 for three stones and two irons, the least-squares
line through the five points with equal weights, and the lead of ocean sediments (page 235), which is not in the fit.
The age is eq:dcy-isochron with Patterson's decay constants."""

import json
import math
import os
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import DATA, fit_line, rows  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402
from phb.figlib import style  # noqa: E402

ALT = ("A plot of the ratio lead-207 to lead-204, from 5 to 40, against the ratio lead-206 to lead-204, from 0 to 55. "
       "Five filled dots: Canyon Diablo and Henbury close together near 9.5 and 10.4 at the lower left, Forest City "
       "and Modoc close together near 19.4 and 15.9, and Nuevo Laredo at 50.3 and 34.9 at the upper right. A straight "
       "line passes through them, labelled slope 0.603 and t = 4.58 times ten to the nine years. An open circle at "
       "19.0 and 15.8, labelled ocean sediments, lies on the line.")

T1 = rows("patterson1956", "table1")
X = [float(r["Pb206_Pb204"]) for r in T1]
Y = [float(r["Pb207_Pb204"]) for r in T1]
with open(os.path.join(DATA, "patterson1956", "extract", "conditions.json")) as f:
    COND = json.load(f)
OCEAN = (COND["ocean_sediment"]["Pb206_Pb204"], COND["ocean_sediment"]["Pb207_Pb204"])
L5, L8, RU = (COND["constants"][k] for k in ("lambda_U235_per_yr", "lambda_U238_per_yr", "U238_U235"))
B0, B1 = fit_line(X, Y)


def age(slope):
    """eq:dcy-isochron solved for t by bisection."""
    lo, hi = 1e8, 1e10
    for _ in range(200):
        m = (lo + hi) / 2
        f = lambda t: (math.exp(L5 * t) - 1) / (math.exp(L8 * t) - 1) / RU - slope  # noqa: E731
        lo, hi = (lo, m) if f(lo) * f(m) <= 0 else (m, hi)
    return (lo + hi) / 2


T = age(B1)
assert f"{B1:.3f}" == "0.603" and f"{T / 1e9:.2f}" == "4.58" and abs(B0 + B1 * OCEAN[0] - OCEAN[1]) < 0.1
assert [r["meteorite"].split(",")[0] for r in T1] == ["Nuevo Laredo", "Forest City", "Modoc", "Henbury",
                                                       "Canyon Diablo"]
GROUPS = [("Forest City and Modoc", (1, 2), (12, 22.5), "above"),
          ("Canyon Diablo and Henbury", (3, 4), (16, 7.5), "right")]


@figure("q1-07-isochron", size=(WIDE, 2.7), alt=ALT)
def isochron(c):
    g = ph.Frame(c, (0, 55), (5, 40), box=(0, 0, 4.4, 2.9))
    g.axes(r"{}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}", r"{}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}",
           xticks=[0, 10, 20, 30, 40, 50], yticks=[5, 10, 15, 20, 25, 30, 35, 40])
    g.curve(lambda x: B0 + B1 * x, 3, 54, color="series1")
    for x, y in zip(X, Y, strict=True):
        g.point(x, y, color="ink", r=1.8)
    c.text(g(X[0], Y[0]) + (-0.1, 0), "Nuevo Laredo", pos="left")
    for name, (i, j), at, pos in GROUPS:
        x, y = (X[i] + X[j]) / 2, (Y[i] + Y[j]) / 2
        c.segment(g(x, y), g(*at), color="muted", width=style.GRID)
        c.text(g(*at) + ((0.05, 0) if pos == "right" else (0, 0.02)), name, pos=pos)
    g.point(*OCEAN, color="series2", r=2.2, hollow=True)
    c.segment(g(*OCEAN), g(26, 12), color="series2", width=style.GRID)
    c.text(g(26, 12) + (0.05, 0), "ocean sediments", pos="right", color="series2")
    c.text(g(3, 36), f"slope {B1:.3f}", pos="right", color="series1")
    c.text(g(3, 32), rf"$t = {T / 1e9:.2f} \times 10^{{9}}\,\mathrm{{yr}}$", pos="right", color="series1")
