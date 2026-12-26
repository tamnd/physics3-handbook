"""F4, Chapter 11, fig:grn-exr-corner. A charge in a right-angled corner of two grounded sheets, and its images.

In units of a: the sheets on the positive x and y half axes, hatched outside the corner; q at (1, 1) in the accent;
the images -q at (-1, 1) and (1, -1), +q at (-1, -1), dashed circles; the planes carried on as thin dashed lines. The
potential of the four is zero on both axes (asserted at sample points).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FOUR = [(1, (1, 1)), (-1, (-1, 1)), (-1, (1, -1)), (1, (-1, -1))]
phi = lambda x, y: sum(q / math.hypot(x - p[0], y - p[1]) for q, p in FOUR)
assert max(abs(phi(t, 0)) + abs(phi(0, t)) for t in (0.1, 0.7, 1.3, 2.9)) < 1e-12

ALT = ("Two metal sheets meet at a right angle, seen end on as two lines from a corner, one going right and one going "
       "up. A charge q sits in the corner at the same distance a from both. Dashed circles mark the three images in "
       "the other three quarters: minus q to the left of the up sheet, minus q below the right sheet, and plus q "
       "diagonally across the corner.")


@figure("f4-11-exr-corner", size=(WIDE, 1.9), alt=ALT)
def corner(c):
    c.path([(-2.2, 0), (0, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0, -2.2), (0, 0)], color="muted", width=style.CONSTR, dash="dashed")
    ph.surface(c, (0, 0), (2.2, 0))
    ph.surface(c, (0, 2.2), (0, 0))
    ph.charge(c, (1, 1), 1, r=0.16, label="q")
    for q, (x, y) in FOUR[1:]:
        c.circle((x, y), 0.16, color="ink", width=style.CTRL, dash="dashed")
        c.label((x + 0.13, y + 0.13), "+q" if q > 0 else "-q", pos="above right", size="small", gap=2)
    ph.dimension(c, (1, 0), (1, 1), "a", offset=0.0)
    ph.dimension(c, (0, 1.5), (1, 1.5), "a", offset=0.0)
