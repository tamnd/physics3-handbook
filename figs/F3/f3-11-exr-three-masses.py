"""F3, Chapter 11, fig:eig-exr-three-masses. Three masses and four springs between two walls, exr:eig-three-masses.

Walls 9.1 apart (units of the drawing); three carts 1.1 wide at 2.0, 4.55 and 7.1, so that the four springs are each
1.45 long at rest (asserted). Arrows from the rest places give x1, x2 and x3. The modes of K/k = [[2, -1, 0],
[-1, 2, -1], [0, -1, 2]] are 2 - sqrt 2, 2 and 2 + sqrt 2 (asserted), for the solution.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WALLS, REST, W, H, R = (0.0, 9.1), (2.0, 4.55, 7.1), 1.1, 0.48, 0.1
GAPS = [REST[0] - W / 2] + [REST[i + 1] - REST[i] - W for i in range(2)] + [WALLS[1] - REST[2] - W / 2]
assert all(abs(g - 1.45) < 1e-12 for g in GAPS)
KM = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], float)
assert np.allclose(np.linalg.eigvalsh(KM), (2 - math.sqrt(2), 2, 2 + math.sqrt(2)))

ALT = ("Three carts, each labelled m, on a level track between two walls, joined to each other and to the walls by "
       "four springs, each labelled k. Under each cart an arrow pointing right from its rest place is labelled x1, "
       "x2 and x3.")


@figure("f3-11-exr-three-masses", size=(FULL, 1.35), alt=ALT)
def exr_three_masses(c):
    ph.ground(c, WALLS[0], WALLS[1], 0.0)
    ph.wall(c, WALLS[0], 0.0, 1.05)
    ph.wall(c, WALLS[1], 0.0, 1.05, side="right")
    hy = 1.5 * R + H / 2
    ends = [WALLS[0]] + [x for r in REST for x in (r - W / 2, r + W / 2)] + [WALLS[1]]
    for i in range(4):
        ph.spring(c, (ends[2 * i], hy), (ends[2 * i + 1], hy), coils=5, width=0.2, label="k")
    for i, x in enumerate(REST):
        ph.cart(c, (x, 0), w=W, h=H, r=R, color="muted", label="m")
        c.path([(x, -0.12), (x, -0.32)], color="ink", width=style.AXIS)
        c.arrow((x, -0.22), (x + 0.75, -0.22), color="ink", width=style.VECTOR, label=f"x_{i + 1}", pos="right")
