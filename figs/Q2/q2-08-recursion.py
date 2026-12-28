"""Q2, Chapter 8, fig:hyd-recursion. The coefficients of the series for l = 0 and three values of kappa, as chains.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import factor, near  # noqa: E402

ROWS = [(1.0, r"\kappa = 1", ["1", "0", "0", "0", "0"], ["0", "", "", ""]),
        (0.5, r"\kappa = \tfrac12", ["1", "-0.5", "0", "0", "0"], ["-0.5", "0", "", ""]),
        (0.6, r"\kappa = 0.6", ["1", "-0.4", "-0.027", "-0.0036", "-0.00050"], ["-0.4", "0.067", "0.13", "0.14"])]
ALT = ("Three rows of five boxes for the coefficients c0 to c4, with arrows from box to box. First row, kappa equal to 1: the first box "
       "holds 1, the arrow holds 0, and all others are 0. Second row, kappa one half: 1, then minus 0.5, then zeros. Third row, kappa 0.6: "
       "1, minus 0.4, minus 0.027, minus 0.0036, minus 0.00050, and an arrow leads on.")
for kappa, _, cs, fs in ROWS:
    c = 1.0
    for k in range(4):
        q = factor(kappa, k)
        assert not fs[k] or abs(float(fs[k]) - q) < 0.005, (kappa, k, q)
        c *= q
        assert abs(float(cs[k + 1]) - c) <= 0.02 * abs(c) + 1e-12, (kappa, k, c)
assert near(factor(0.6, 1), 0.067, 3)


@figure("q2-08-recursion", size=(FULL, 2.3), alt=ALT)
def recursion(c):
    dx, dy, w, h = 2.75, 1.65, 0.68, 0.36
    for k in range(5):
        c.label((k * dx, 0.62), f"c_{k}", pos="above", size="footnotesize", gap=2)
    for i, (kappa, name, cs, fs) in enumerate(ROWS):
        y = -i * dy
        c.text((-3.15, y), f"({'abc'[i]})", size="footnotesize")
        c.label((-1.75, y), name, pos="center", size="footnotesize")
        for k, v in enumerate(cs):
            live = v != "0"
            c.polygon([(k * dx - w, y - h), (k * dx + w, y - h), (k * dx + w, y + h), (k * dx - w, y + h)],
                      color="ink" if live else "muted", width=style.CTRL, fill="accent!18" if live else None)
            c.label((k * dx, y), v, pos="center", size="footnotesize", color="ink" if live else "muted")
        for k, v in enumerate(fs):
            if v:
                end = v == "0"
                c.arrow((k * dx + w + 0.06, y), ((k + 1) * dx - w - 0.06, y), color="ink" if end else "accent", width=style.VECTOR)
                c.label(((k + 0.5) * dx, y), v, pos="above", size="footnotesize", color="ink" if end else "accent", gap=3)
        if kappa == 0.6:
            c.arrow((4 * dx + w + 0.06, y), (4 * dx + w + 0.7, y), color="accent", width=style.VECTOR)
