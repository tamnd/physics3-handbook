"""Q2, Chapter 1, fig:wfn-arrows. The two amplitudes and their sum at the three places of tbl:wfn-three-places.

The lengths are the roots of one(t), the relative phase is 2 pi t/GAP (eq:wfn-delta). Arrows on one line are drawn a
little apart so that each can be seen. The square of the length of the sum is both(t), asserted.
"""

import cmath
import math
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph  # noqa: F401

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, both, one  # noqa: E402

ALT = ("Three panels with arrows. In panel a, at the centre, two equal arrows lie one behind the other along one "
       "line, and the thick arrow of the sum below them is twice as long. In panel b the second arrow stands at a "
       "right angle on the tip of the first, and the thick sum runs along the diagonal. In panel c, at the dark "
       "place, the second arrow runs back along the first to its start, and only a dot is left for the sum.")
for t, turn in ((0, 0), (GAP / 4, 90), (GAP / 2, 180)):
    r = math.sqrt(one(t))
    assert abs(abs(r + cmath.rect(r, 2 * math.pi * t / GAP)) ** 2 - both(t)) < 1e-9
    assert abs(math.degrees(2 * math.pi * t / GAP) - turn) < 1e-9


@figure("q2-01-arrows", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def arrows(a, b, d):
    for c in (a, b, d):
        c.view(-0.35, 2.35, -0.75, 1.35)
    a.arrow((0, 0.3), (1, 0.3), color="series1", width=1.0)
    a.arrow((1, 0.3), (2, 0.3), color="series2", width=1.0)
    a.arrow((0, 0), (2, 0), color="ink", width=1.8)
    a.label((0.5, 0.3), r"\Psi_1", pos="above", color="series1")
    a.label((1.5, 0.3), r"\Psi_2", pos="above", color="series2")
    a.label((1, 0), r"\Psi_1 + \Psi_2", pos="below", gap=4)
    a.caption = "at the centre"
    r = math.sqrt(one(GAP / 4))
    b.arrow((0.4, 0), (0.4 + r, 0), color="series1", width=1.0)
    b.arrow((0.4 + r, 0), (0.4 + r, r), color="series2", width=1.0)
    b.arrow((0.4, 0), (0.4 + r, r), color="ink", width=1.8)
    b.label((0.9, 0), r"\Psi_1", pos="below", color="series1")
    b.label((0.4 + r, 0.5), r"\Psi_2", pos="right", color="series2")
    b.label((0.86, 0.5), r"\Psi_1 + \Psi_2", pos="above left", gap=1)
    b.caption = "halfway"
    r = math.sqrt(one(GAP / 2))
    d.arrow((0.5, 0.15), (0.5 + r, 0.15), color="series1", width=1.0)
    d.arrow((0.5 + r, -0.05), (0.5, -0.05), color="series2", width=1.0)
    d.label((1.0, 0.15), r"\Psi_1", pos="above", color="series1")
    d.label((1.0, -0.05), r"\Psi_2", pos="below", color="series2")
    d.point((0.3, 0.05), color="ink", r=2.6)
    d.label((0.3, 0.05), "0", pos="left", gap=5)
    d.caption = "at the dark place"
