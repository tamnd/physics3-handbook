"""T1, Chapter 2, fig:gas-box. One molecule in a cubic box, and many.

(a) The box seen along z, a square of side L. One molecule comes in to the right wall with the velocity (v_x, v_y)
and leaves with (-v_x, v_y); the components are drawn at the wall. The wall receives the momentum 2 m v_x (arrow to
the right on the wall). The path of the molecule between hits on the right wall is dashed. (b) The same box with 24
molecules at seeded random places, with velocities in random directions and of random sizes (random.Random(3)).
Asserted: every arrow of (b) stays inside the box.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = 2.0
HIT = (L, 1.2)                    # the point where the molecule hits the right wall
V = (0.55, 0.3)                   # its velocity before the hit, in the units of the drawing

rng = random.Random(3)
MOLS = []
while len(MOLS) < 24:
    p = (rng.uniform(0.15, L - 0.15), rng.uniform(0.15, L - 0.15))
    a, s = rng.uniform(0, 2 * math.pi), rng.uniform(0.15, 0.35)
    q = (p[0] + s * math.cos(a), p[1] + s * math.sin(a))
    if all(math.dist(p, m[0]) > 0.3 for m in MOLS) and 0.05 < q[0] < L - 0.05 and 0.05 < q[1] < L - 0.05:
        MOLS.append((p, q))
assert all(0 < q[0] < L and 0 < q[1] < L for _, q in MOLS)

ALT = ("Two drawings of a square box of side L. (a) One molecule hits the right wall and bounces: its velocity "
       "before the hit points up and to the right, after the hit up and to the left. The part along x is reversed "
       "and the part along y is the same. An arrow on the wall shows the momentum 2 m v x that the wall receives. "
       "(b) The same box with 24 molecules, each with an arrow for its velocity, pointing in all directions.")


def box(c):
    c.path([(0, 0), (L, 0), (L, L), (0, L)], color="ink", width=style.CURVE, closed=True)


@figure("t1-02-box", size=(FULL, 2.4), panels=2, alt=ALT)
def gas_box(a, b):
    box(a)
    p0 = (HIT[0] - 2.2 * V[0], HIT[1] - 2.2 * V[1])
    a.path([p0, HIT], color="muted", width=style.CTRL, dash="dashed")
    a.arrow((HIT[0] - V[0], HIT[1] - V[1]), HIT, color="accent", width=style.VECTOR)
    a.text((HIT[0] - V[0], HIT[1] - V[1]), "before", pos="below right", gap=3)
    a.point(HIT, r=2.2)
    a.arrow(HIT, (HIT[0] - V[0], HIT[1] + V[1]), color="accent", width=style.VECTOR)
    a.text((HIT[0] - V[0], HIT[1] + V[1]), "after", pos="above", gap=3)
    a.arrow((L, 0.45), (L + 0.45, 0.45), color="ink", width=style.VECTOR, label=r"2 m v_x", pos="below")
    ph.dimension(a, (0, -0.2), (L, -0.2), "L")
    a.caption = "one molecule"

    box(b)
    for p, q in MOLS:
        b.arrow(p, q, color="accent", width=style.VECTOR)
        b.point(p, r=1.8)
    b.caption = "many molecules"
