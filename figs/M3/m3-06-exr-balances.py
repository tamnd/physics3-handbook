"""M3, Chapter 6, fig:sml-exr-balances (exr:sml-balances). The four balances of a double pendulum of two equal point
masses on light rods of one length, labelled by (theta_1, theta_2) from the downward vertical: (0, 0), (0, pi),
(pi, 0) and (pi, pi). In the two mixed balances the lower bob stands at the level of the pivot; there the rods are
drawn as a narrow V, each 10 degrees off the vertical, and the bar of the pivot only on the other side, so that both
rods show."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LR, TILT = 0.75, np.radians(10)
CASES = ((0, 0), (0, 1), (1, 0), (1, 1))
LABELS = (r"(0, 0)", r"(0, \pi)", r"(\pi, 0)", r"(\pi, \pi)")
ALT = ("Four double pendulums side by side, each hanging from a pivot on a short bar. In the first both rods point "
       "down. In the second the upper rod points down and the lower rod points back up beside the pivot, a narrow "
       "V. In the third the upper rod points up and the lower rod hangs back down beside the pivot, an upside-down "
       "V. In the fourth both rods point up. Under them are the angle pairs 0, 0; 0, pi; pi, 0; and pi, pi.")


@figure("m3-06-exr-balances", size=(FULL, 1.9), alt=ALT)
def balances(c):
    for j, ((u1, u2), lab) in enumerate(zip(CASES, LABELS)):
        x0 = -3.0 + 2.0 * j
        piv = np.array([x0, 0.0])
        mixed = u1 != u2
        c.segment((x0 - 0.3, 0.0), (x0 + (0.0 if mixed else 0.3), 0.0), color="ink", width=ph.PART)
        e = TILT if mixed else 0.0
        d1 = LR * np.array([np.sin(e), np.cos(e) if u1 else -np.cos(e)])
        d2 = LR * np.array([np.sin(e), np.cos(e) if u2 else -np.cos(e)])
        p1 = piv + d1
        p2 = p1 + d2
        c.segment(tuple(piv), tuple(p1), color="ink", width=ph.PART)
        c.segment(tuple(p1), tuple(p2), color="ink", width=ph.PART)
        c.point(tuple(piv), color="ink", hollow=True, r=1.8)
        c.point(tuple(p1), color="ink", r=3.2)
        c.point(tuple(p2), color="ink", r=3.2)
        c.label((x0, -1.9), lab, pos="center")
    c.view(-3.7, 3.7, -2.1, 1.65)
