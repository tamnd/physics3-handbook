"""F3, Chapter 11, fig:eig-exr-unequal-carts. Two carts of mass m and 2m and three springs k, exr:eig-unequal-carts.

Walls 7.4 apart (units of the drawing); a cart 1.0 wide at 2.2 and a cart 1.6 wide (twice the mass) at 4.8, so that
the springs are 1.7, 1.3 and 1.8 long (asserted to be positive and at least 1.2). For m = 0.50 kg and k = 20 N/m
the modes of K a = omega^2 M a are u = m omega^2/k = (3 -+ sqrt 3)/2 = 0.634 and 2.366, so 5.04 and 9.73 rad/s
(asserted), for the solution.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K = 0.50, 20.0
KM = K * np.array([[2.0, -1.0], [-1.0, 2.0]])
MM = np.diag([M, 2 * M])
s = 1 / np.sqrt(np.diag(MM))
LAM = np.linalg.eigvalsh(s[:, None] * KM * s[None, :])
U = LAM * M / K
assert np.allclose(np.round(U, 3), (0.634, 2.366)) and np.allclose(U, ((3 - math.sqrt(3)) / 2, (3 + math.sqrt(3)) / 2))
assert np.allclose(np.round(np.sqrt(LAM), 2), (5.04, 9.73))
WALLS, REST, WS, H, R = (0.0, 7.4), (2.2, 4.8), (1.0, 1.6), 0.48, 0.1
GAPS = (REST[0] - WS[0] / 2, REST[1] - WS[1] / 2 - REST[0] - WS[0] / 2, WALLS[1] - REST[1] - WS[1] / 2)
assert all(g >= 1.2 for g in GAPS)

ALT = ("Two carts on a level track between two walls, joined to each other and to the walls by three springs, each "
       "labelled k. The left cart is labelled m and the right cart, larger, is labelled 2m. Arrows under them give "
       "the shifts x1 and x2.")


@figure("f3-11-exr-unequal-carts", size=(FULL, 1.35), alt=ALT)
def exr_unequal_carts(c):
    ph.ground(c, WALLS[0], WALLS[1], 0.0)
    ph.wall(c, WALLS[0], 0.0, 1.05)
    ph.wall(c, WALLS[1], 0.0, 1.05, side="right")
    hy = 1.5 * R + H / 2
    ends = [WALLS[0], REST[0] - WS[0] / 2, REST[0] + WS[0] / 2, REST[1] - WS[1] / 2, REST[1] + WS[1] / 2, WALLS[1]]
    for i in range(3):
        ph.spring(c, (ends[2 * i], hy), (ends[2 * i + 1], hy), coils=5, width=0.2, label="k")
    for i, (x, w, lab) in enumerate(zip(REST, WS, ("m", "2m"))):
        ph.cart(c, (x, 0), w=w, h=H, r=R, color="muted", label=lab)
        c.path([(x, -0.12), (x, -0.32)], color="ink", width=style.AXIS)
        c.arrow((x, -0.22), (x + 0.75, -0.22), color="ink", width=style.VECTOR, label=f"x_{i + 1}", pos="right")
