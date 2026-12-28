"""Q2, Chapter 2, fig:sst-grid-error. The error of the lowest level of a well of 0.5 nm and 10 eV, computed on a grid
with hard walls 1 nm from the middle, against the step, both on logarithmic scales; the point at the edge has 10 eV or
5 eV (tbl:sst-grid, asserted). The straight lines have the slopes 1 and 2.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS, Z10, radius  # noqa: E402
from _q2_02b import rung  # noqa: E402

TRUE = 10 * (Z10[0] / radius(10, 0.5)) ** 2
STEPS = (0.05, 0.025, 0.0125, 0.01, 0.005, 0.0025)


def lowest(h, edge):
    u = []
    for j in range(1, round(2 / h)):
        d = abs(-1 + j * h) - 0.25
        u.append(edge if abs(d) < 1e-9 else 0.0 if d < 0 else 10.0)
    return rung(1, u, EPS / h ** 2)


ERR = {edge: [lowest(h, edge) - TRUE for h in STEPS] for edge in (10, 5)}
assert [f"{TRUE + ERR[k][i]:.3f}" for k in (10, 5) for i in (0, 3, 4)] == [
    "1.093", "0.991", "0.976", "0.984", "0.962", "0.961"]
ALT = ("A graph with logarithmic scales. The step h runs from 0.002 to 0.05 nanometres and the error from "
       "0.00005 to 0.2 electronvolts. Six squares lie on a straight line from 0.0076 at the smallest step to "
       "0.13 at the largest. Six dots lie on a line twice as steep, from 0.00006 to 0.023.")


@figure("q2-02-grid-error", size=(WIDE, 2.7), alt=ALT)
def grid_error(c):
    g = ph.Frame(c, (math.log10(0.002), math.log10(0.07)), (-4.4, -0.6), box=(0, 0, 7.4, 4.6))
    g.axes("h", "", "nm", "", xticks=[math.log10(h) for h in (0.002, 0.005, 0.01, 0.02, 0.05)], yticks=[-4, -3, -2, -1],
           xticklabels=["0.002", "0.005", "0.01", "0.02", "0.05"], yticklabels=["0.0001", "0.001", "0.01", "0.1"],
           over=(0.2, 0.1))
    c.label(g(g.xr[0], -0.6), r"E - E_1\;(\mathrm{eV})", pos="above", gap=6)
    for edge, slope, col in ((10, 1, "ink"), (5, 2, "accent")):
        lx = [math.log10(h) for h in STEPS]
        ly = [math.log10(e) for e in ERR[edge]]
        k = ly[-1] - slope * lx[-1]
        c.segment(g(lx[-1] - 0.05, k + slope * (lx[-1] - 0.05)), g(lx[0] + 0.05, k + slope * (lx[0] + 0.05)), color=col,
                  width=style.CTRL)
        for x, y in zip(lx, ly):
            if edge == 10:
                px, py = g(x, y)
                c.polygon([(px - .07, py - .07), (px + .07, py - .07), (px + .07, py + .07), (px - .07, py + .07)],
                          fill=col, color=col, width=style.AXIS)
            else:
                c.point(g(x, y), color=col, r=2.4)
