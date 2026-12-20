"""M2, Chapter 6, fig:weq-hit. A straight string at rest whose middle part, |x| < ell, is struck so that it moves up at u.

d'Alembert's solution of _m2_06.hit: y = (1/2v) times the integral of the initial velocity from x - vt to x + vt. Rows
at vt = 0 (the speeds, as arrows), ell/2, ell and 3 ell. The middle rises at the speed u until vt = ell; from then on the string
has a flat top at the height u ell/v that widens to both sides at v, with ramps of width 2 ell at its ends.
"""

import numpy as np

from _m2_06 import hit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four rows for four times, growing downward. Top: a straight string with upward arrows of the same length "
       "over its middle part, from minus ell to ell, for the speed given by a hammer. Second row: the middle has risen "
       "and the string has a flat top with sloping ends. Third row: the string has a flat top with two ramps. "
       "Bottom: the flat top is wider and at the same height, u ell over v, and its ramps move outward.")

C, ROW, U = 0.5, 0.95, 1.0
TIMES = ((0, "vt = 0"), (0.25, "vt = \\ell/2"), (0.5, "vt = \\ell"), (1.5, "vt = 3\\ell"))
SC = 0.7                                     # the drawing height of u ell/v

assert abs(float(hit(0.0, 10.0, U, C)) - U * C) < 1e-12     # the flat top u ell/v with v = 1


@figure("m2-06-hit", size=(FULL, 2.6), alt=ALT)
def hit_fig(c):
    xs = np.linspace(-2.6, 2.6, 521)
    for i, (vt, name) in enumerate(TIMES):
        y0 = -i * ROW
        c.path([(x, y0 + SC / C * float(hit(x, vt, U, C))) for x in xs], color="ink", width=1.5)
        c.label((-2.7, y0 + 0.15), name, pos="left")
        if vt == 0:
            for x in np.linspace(-C + 0.05, C - 0.05, 5):
                c.arrow((x, y0), (x, y0 + 0.35), color="accent")
            c.label((C, y0 + 0.35), "u", pos="right", color="accent")
            for x in (-C, C):
                c.tick((x, y0), (0, 1))
            c.label((-C, y0), "-\\ell", pos="below")
            c.label((C, y0), "\\ell", pos="below")
    y0 = -3 * ROW
    c.segment((-0.4, y0), (0.8, y0), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (0.5, y0), (0.5, y0 + SC), "u\\ell/v", offset=0.0)
