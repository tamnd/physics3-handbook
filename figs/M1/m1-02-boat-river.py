"""M1, Chapter 2, fig:boat-river.

The boat of ex:boat-river, seen from above. The water flows downstream (to the right) at u = 1.5 m/s. The boat moves
at v' = 2.5 m/s relative to the water, heading phi = arcsin(u/v') = 36.9 degrees upstream from the line across. The sum
v = v' + u points straight across at sqrt(v'^2 - u^2) = 2.0 m/s. The arrows are to scale (1 m/s to 1 unit); the
width of the river is not.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

U, VP = 1.5, 2.5
PHI = math.asin(U / VP)
assert abs(math.degrees(PHI) - 36.87) < 0.01 and abs(math.sqrt(VP ** 2 - U ** 2) - 2.0) < 1e-12
W = 3.4                     # the width of the river in the drawing

ALT = ("A river seen from above, between two banks, with the water flowing to the right. From a boat on the near "
       "bank, an arrow v prime points up and to the left, 36.9 degrees from the line across. From its tip an arrow u "
       "points to the right, and the sum v points straight across the river to the far bank.")


@figure("m1-02-boat-river", size=(WIDE, 2.5), alt=ALT)
def boat(c):
    ph.surface(c, (-3.0, 0), (3.0, 0))
    ph.surface(c, (3.0, W), (-3.0, W))
    for x, y in ((-2.6, 0.8), (-2.6, 2.4), (1.6, 0.8), (1.6, 2.6), (-2.2, 1.6), (1.9, 1.7)):
        c.arrow((x, y), (x + 0.6, y), color="muted", width=0.5)
    c.label((-2.3, 2.4), r"\text{water}", pos="above", color="muted")
    p = np.array([0.0, 0.0])
    c.helper(p, (0, W))
    vp = VP * np.array([-math.sin(PHI), math.cos(PHI)])
    tip = ph.tip_to_tail(c, p, [vp, (U, 0)], labels=[r"\mathbf{v}'", r"\mathbf{u}"], total=r"\mathbf{v}")
    assert np.allclose(tip, (0, 2.0))
    c.angle(p, (0, 1), vp, label=r"\phi", r=24)
    c.polygon([(-0.12, -0.05), (0.12, -0.05), (0.12, 0.25), (0, 0.42), (-0.12, 0.25)], color="ink", width=0.6,
              fill="white")
    c.label((0.1, W), r"\text{far bank}", pos="above right")
