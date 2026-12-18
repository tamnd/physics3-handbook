"""E1, Chapter 4, fig:pot-eq-point. The equipotentials and the field lines of a positive point charge.

With kq = 1 and r0 = 1, the equipotentials V = 1, 2, ..., 6 are the circles r = 1/V, drawn by the kit from the
potential of the charge (ph.equipotentials), and the field lines are the radial lines (ph.field_lines, 16 lines).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

CH = [(1.0, (0.0, 0.0))]
BOX = (-1.25, 1.25, -1.25, 1.25)
LEVELS = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]

ALT = ("A positive point charge at the centre with sixteen straight field lines going out from it, and six dashed "
       "circles round it for equal steps of potential. The circles are far apart at large radius and crowd together "
       "near the charge.")


@figure("e1-04-eq-point", size=(WIDE, 2.6), alt=ALT)
def eq_point(c):
    curves = ph.equipotentials(c, CH, LEVELS, box=BOX, n=200)
    for v in LEVELS:      # each curve is the circle r = 1/V
        pts = np.concatenate(curves[v])
        assert np.allclose(np.hypot(pts[:, 0], pts[:, 1]), 1 / v, atol=0.02)
    ph.field_lines(c, CH, n=16, box=BOX, start=0.13, phase=0.25)
    for v in (1, 2, 3):
        t = math.radians(-35)
        c.label((math.cos(t) / v, math.sin(t) / v), rf"{v}", pos="right", size="footnotesize", color="mutedtext",
                halo=True, tick=True)
