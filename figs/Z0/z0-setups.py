"""Z0, the gallery of the physics kit (docs/figures.md): set-ups. A block on an incline with tilted axes, a spring
to a wall, and an Atwood machine. rope_over finds the tangent points of the rope on the pulley."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


@figure("z0-setups", size=(FULL, 2.0), panels=3, ratios=(1.2, 1, 1.1),
        alt="A block of mass m on an incline, with x along the slope and y across it; a block on a spring of "
            "constant k fixed to a wall; two blocks m_1 and m_2 that hang from a rope over a pulley.")
def setups(a, b, c):
    s = ph.incline(a, base=3.0, angle=30)
    blk = ph.block_on(a, s, 1.6, 0.7, 0.45, label="m")
    ph.coord_axes(a, blk.side("top") + 0.15 * s.n, 0.6, labels=("x", "y"), angle=s.tilt, color="muted")
    a.caption = "an incline"
    ph.wall(b, 0, 0, 1.0, side="left")
    ph.ground(b, 0, 2.8)
    ph.spring(b, (0, 0.3), (1.6, 0.3), label="k")
    ph.block(b, (1.95, 0.3), 0.7, 0.6, label="m")
    b.caption = "a spring"
    ph.ceiling(c, -0.5, 0.5, 2.4)
    r = 0.3
    p = ph.pulley(c, (0, 1.9), r, support=(0, 2.4))
    m1 = ph.block(c, (-r, 0.6), 0.4, 0.4, label="m_1")
    m2 = ph.block(c, (r, 1.0), 0.4, 0.4, label="m_2")
    length = ph.rope_over(c, p, m1.side("top"), m2.side("top"))
    assert math.isclose(length, (1.9 - 0.8) + (1.9 - 1.2) + math.pi * r)   # two straight parts and half the rim
    c.caption = "a pulley"
