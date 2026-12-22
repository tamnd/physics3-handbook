"""E3, Chapter 2, fig:rfr-exr-mirror (exr:rfr-mirror-walk). A child 1.60 m tall, with her eyes at 1.50 m, 1.0 m from a
wall mirror 0.50 m tall whose lower edge is 1.00 m above the floor. The ray from her knee, at 2 x 1.00 - 1.50 = 0.50 m,
reaches her eye by way of the lower edge of the mirror (asserted: equal angles).
"""

import numpy as np

from _e3_02 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

H, EYE_H, LOW, TALL, DIST = 1.60, 1.50, 1.00, 0.50, 1.0
X0 = 0.07
KNEE = np.array([X0, 2 * LOW - EYE_H])
EYE = np.array([X0, EYE_H])
M = np.array([DIST, LOW])
assert abs((M - KNEE)[1] + (M - EYE)[1]) < 1e-12

ALT = ("A child stands on the floor facing a wall mirror to her right. The mirror hangs on the wall with its lower "
       "edge 1.00 metre above the floor and is 0.50 metres tall. A ray goes from her knee up to the lower edge of the "
       "mirror and reflects to her eye.")


def m(x):
    return f"{x:.2f}\\ \\mathrm{{m}}"


@figure("e3-02-exr-mirror", size=(W(0.6), 2.3), alt=ALT)
def exr_mirror(c):
    c.view(-0.5, 1.75, -0.2, 1.8)
    ph.ground(c, -0.4, DIST, 0.0)
    ph.wall(c, DIST, 0.0, 1.75, side="right")
    ph.person(c, (0.0, 0.0), h=H, arm=-80)
    c.segment((DIST - 0.02, LOW), (DIST - 0.02, LOW + TALL), color="accent", width=3.0)
    ray(c, KNEE, M, width=style.VECTOR)
    ray(c, M, EYE, width=style.VECTOR)
    c.point(KNEE, r=1.8)
    ph.dimension(c, (DIST, 0.0), (DIST, LOW), m(LOW), offset=-0.3)
    ph.dimension(c, (DIST, LOW), (DIST, LOW + TALL), m(TALL), offset=-0.3)
