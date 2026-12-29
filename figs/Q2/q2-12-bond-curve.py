"""Q2, Chapter 12, fig:vwk-bond-curve. The energy of the ion H2+ against the distance of the protons.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import EXACT, ion, near, smooth  # noqa: E402

LOW = min((ion(0.8 + 0.001 * i)[0], 0.8 + 0.001 * i) for i in range(7000))
assert near(LOW[1], 2.49, 0.004) and near(LOW[0], -1.76, 0.006)
ALT = ("The energy in electronvolts against the distance of the protons from 0 to 8 Bohr radii. The black curve of the difference falls from the top toward zero and stays "
       "positive. The red curve of the sum falls below zero near 1.5, has its lowest point at 2.49 with minus 1.76, and rises back to "
       "zero. The dashed exact curve lies below the red one everywhere, with its lowest point at 2.0 and minus 2.79.")


@figure("q2-12-bond-curve", size=(FULL, 3.0), alt=ALT)
def bond(c):
    f = ph.Frame(c, (0, 8), (-4, 6), box=(0, 0, 9.6, 5.0))
    f.axes("R/a_0", r"\Delta E", "", "eV", xticks=range(9), yticks=(-4, -2, 0, 2, 4, 6), over=(0.25, 0.2))
    rs = [0.8 + 0.02 * i for i in range(361)]
    c.path([f(r, smooth(EXACT, r)) for r in rs if smooth(EXACT, r) < 5.2], color="ink", width=style.VECTOR, dash="dashed")
    c.path([f(r, ion(r)[1]) for r in rs if ion(r)[1] < 6], color="ink", width=style.CURVE)
    c.curve([f(r, ion(r)[0]) for r in rs if ion(r)[0] < 6])
    c.point(f(LOW[1], LOW[0]), color="accent")
    c.label(f(3.2, ion(3.2)[1]), r"\psi_-", pos="above right", gap=3)
    c.label(f(3.6, ion(3.6)[0]), r"\psi_+", pos="above left", color="accent", gap=3)
    c.text(f(1.75, -2.75), "exact", pos="below left", gap=3)
