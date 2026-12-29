"""Q2, Chapter 10, fig:idp-distance. The density of the distance of two particles in the states 1 and 2 of a box.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near, pair, spread  # noqa: E402

BOSE, NONE, FERMI = (lambda d, s=s: spread(pair(1, 2, s), d) for s in (1, 0, -1))
DS = [i / 200 for i in range(201)]
for f, rms in ((BOSE, 0.196), (NONE, 0.321), (FERMI, 0.410)):
    v = [f(d) for d in DS]
    assert near(sum(v) / 200 - v[0] / 400, 1, 2e-3)
    assert near((sum(x * d * d for x, d in zip(v, DS)) / 200) ** 0.5, rms, 2e-3)
BEST = max(DS, key=FERMI)
assert near(BEST, 0.365, 0.006) and near(FERMI(BEST), 2.53, 0.01)
ALT = ("Three curves against the distance from 0 to 1 in units of the box. The red one, for bosons, starts at 4 and falls to "
       "nearly nothing at 0.5. The dashed one, for particles that differ, starts at 2 and falls slowly. The black "
       "one, for fermions, starts at 0, has its top of 2.5 at 0.37 and falls to 0 at 1.")


@figure("q2-10-distance", size=(0.9 * FULL, 2.6), alt=ALT)
def distance(c):
    g = ph.Frame(c, (0, 1), (0, 4), box=(0, 0, 7.0, 3.4))
    g.axes("d/L", r"\text{probability density}", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=range(5), over=(0.15, 0.35))
    g.curve(BOSE, color="accent", width=style.CURVE)
    g.curve(NONE, color="ink", width=style.AXIS, dash="dashed")
    g.curve(FERMI, color="ink", width=style.CURVE)
    c.text(g(0.13, 3.25), "bosons", pos="right", size="footnotesize", gap=6, color="accent")
    c.text(g(0.5, 2.3), "fermions", pos="right", size="footnotesize", gap=6)
    c.segment(g(0.72, 1.55), g(0.63, 0.86), color="muted", width=style.CTRL)
    c.text(g(0.72, 1.6), "two that differ", pos="above right", size="footnotesize", gap=1)
