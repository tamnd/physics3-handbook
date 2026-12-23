"""S15, Chapter 1, fig:fan-ex-pull (ex:fan-pull). The pull of the sledge rope, 120 N at 30 degrees, drawn to scale on
squared paper with one square for 20 N: a solid arrow 6 squares long from the corner of the grid, and its forward
and upward components dashed, 5.2 squares along the bottom and 3.0 squares up the left edge (PULL_* of
_s15_01a.py), with dotted lines to the tip and the 30 degree arc.
"""

import numpy as np

from _s15_01a import PULL_F, PULL_FX, PULL_FY, PULL_T, parts, unit

from phb.figlib import figure
from phb.figlib import physics as ph

SQ = 20.0                      # newtons for each square
P = np.array([0.0, 0.0])

ALT = ("Squared paper, six squares across and three and a half squares up. From the lower left corner a solid arrow, "
       "marked F equals 120 N, rises to the right at an angle marked 30 degrees, six squares long. A dashed arrow "
       "along the bottom edge, marked F x equals 103.9 N, ends a little past the fifth square. A dashed arrow up the "
       "left edge, marked F y equals 60.0 N, ends at the third square. Dotted lines join their tips to the tip of "
       "the solid arrow. The words one square: 20 N stand under the grid.")


@figure("s15-01-ex-pull", size=(4.6, 2.3), alt=ALT)
def ex_pull(c):
    c.grid(0.0, 6.0, 0.0, 3.5, step=1.0)
    v = (PULL_F / SQ) * unit(PULL_T)
    tip = ph.force(c, P, v, kind="tension")
    c.label(tuple(tip), r"F = 120\,\mathrm{N}", pos="right", gap=3, color="series4")
    t1, t2 = parts(c, P, v, color="series4")
    c.label((PULL_FX / SQ / 2, 0.0), r"F_x = 103.9\,\mathrm{N}", pos="below", gap=4, color="series4")
    c.label((0.0, PULL_FY / SQ / 2), r"F_y = 60.0\,\mathrm{N}", pos="left", gap=4, color="series4")
    c.angle(tuple(P), tuple(t1), tuple(tip), r"30^\circ", r=30)
    c.text((3.0, -0.55), "one square: 20 N", pos="below")
