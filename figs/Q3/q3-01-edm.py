"""Q3, Chapter 1, fig:sym-edm. The error of the electric dipole moment of the electron against the year. Data: data/Q3/edm-limits.
"""

import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/Q3/edm-limits/extract/electron.csv")) as fh:
    ROWS = [r.rstrip("\n").split(",") for r in fh if r[0] in "12"]
ERR = [(int(y), kind.split()[-1], math.hypot(float(e), float(g or 0)) * 1e-28, float(v) * 1e-28) for y, _, kind, v, e, g in ROWS]
assert len(ERR) == 10 and 0.9e6 < ERR[0][2] / ERR[-1][2] < 1.2e6
assert all(abs(v) < 2 * e for _, _, e, v in ERR)
ALT = ("Error in e times centimetres, as powers of ten from ten to the minus 23 down to ten to the minus 30, against the year from 1965 to 2025. Five dark points for atoms fall from "
       "two times ten to the minus 24 in 1970 to seven times ten to the minus 28 in 2002. Five red points for molecules go on from there, from "
       "six times ten to the minus 28 in 2011 to two times ten to the minus 30 in 2023.")


@figure("q3-01-edm", size=(0.9 * FULL, 2.8), alt=ALT)
def edm(c):
    f = ph.Frame(c, (1965, 2025), (-30, -23), box=(0, 0, 8, 4.4))
    f.axes("", "", xticks=range(1970, 2021, 10), yticks=range(-30, -22), yticklabels=[f"10^{{{m}}}" for m in range(-30, -22)], over=(0.25, 0.2))
    c.text(f(1965, -23), "error in e cm", pos="above right", gap=5)
    c.text(f(2025, -30), "year", pos="right", gap=10)
    for kind, color in (("atom", "ink"), ("molecule", "accent")):
        for y, k, e, _ in ERR:
            if k == kind:
                c.point(f(y, math.log10(e)), color=color, r=2.8)
    c.text(f(1991, -25.6), "atoms", pos="right", size="footnotesize", gap=4)
    c.text(f(2009, -28.6), "molecules", pos="left", color="accent", size="footnotesize", gap=4)
