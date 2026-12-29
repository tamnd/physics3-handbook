"""Q2, Chapter 10, fig:idp-ex-exchange. The distance between singlet and triplet in helium, for the exercise idp-exchange-data.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near, rows  # noqa: E402

MEAN = {}
for r in rows("Q2/nist-he-levels/extract/he-levels.csv"):
    if "." in r["configuration"]:
        MEAN.setdefault((r["configuration"][3:], r["term"][0]), []).append((2 * int(r["J"]) + 1, float(r["level_eV"])))
MEAN = {k: sum(w * e for w, e in v) / sum(w for w, _ in v) for k, v in MEAN.items()}
GAP = {l: [(n, MEAN[f"{n}{l}", "1"] - MEAN[f"{n}{l}", "3"]) for n in (2, 3, 4) if (f"{n}{l}", "1") in MEAN] for l in "spd"}
for _k, _want in (("s", (0.796, 0.202, 0.0796)), ("p", (0.254, 0.0799, 0.0342)), ("d", (0.000423, 0.000244))):
    assert all(near(g / w, 1, 0.01) for (_, g), w in zip(GAP[_k], _want)), GAP
ALT = ("Two logarithmic scales, n from 2 to 5 and the energy from 0.0001 to 1 electronvolt. The points for s lie at 0.80, 0.20 and "
       "0.080 for n equal to 2, 3 and 4. The points for p lie at 0.25, 0.080 and 0.034. The points for d, far below, lie "
       "at 0.00042 and 0.00024 for n equal to 3 and 4.")


@figure("q2-10-ex-exchange", size=(0.85 * FULL, 3.2), alt=ALT)
def exchange(c):
    lg = math.log10
    g = ph.Frame(c, (lg(1.8), lg(5.4)), (-4, 0), box=(0, 0, 6.0, 4.8))
    g.axes("n", "2K", "", "eV", xticks=[lg(n) for n in (2, 3, 4, 5)], xticklabels=["2", "3", "4", "5"], yticks=range(-4, 1),
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=(0.15, 0.35))
    for k in range(-4, 0):
        for m in range(2, 10):
            c.segment(g(lg(1.8), k + lg(m)), g(lg(5.4), k + lg(m)), color="light", width=0.5 * style.GRID, layer=0)
    for l, color in (("s", "accent"), ("p", "ink"), ("d", "muted")):
        pts = [g(lg(n), lg(e)) for n, e in GAP[l]]
        c.path(pts, color=color, width=style.CTRL)
        for p in pts:
            c.point(p, color=color, r=2.4)
        c.text(pts[-1], l, pos="right", color=color, gap=6)
