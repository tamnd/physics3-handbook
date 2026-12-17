"""Z0, the gallery of the physics kit (docs/figures.md): a free-body diagram on an incline. The weight, the normal
force and friction, with the weight split along and across the slope. Static friction holds the block."""

import math

from phb.figlib import HALF, figure
from phb.figlib import physics as ph

ANGLE = 25          # degrees
G = 1.6             # the length of the weight arrow


@figure("z0-incline-forces", size=(HALF, 1.9),
        alt="A block at rest on a slope of angle theta. The weight mg points down and splits into mg sin theta "
            "along the slope and mg cos theta into it. The normal force N and the friction f balance the parts.")
def incline_forces(c):
    s = ph.incline(c, base=3.6, angle=ANGLE)
    blk = ph.block_on(c, s, 2.2, 0.7, 0.45)
    th = math.radians(ANGLE)
    along, across = ph.components(c, blk.center, (0, -G), labels=(r"m g \sin\theta", r"m g \cos\theta"),
                                  axis=s.tilt)
    assert math.isclose(abs(along), G * math.sin(th)) and math.isclose(abs(across), G * math.cos(th))
    ph.force(c, blk.center, (0, -G), "m g")
    ph.force(c, blk.side("bottom"), G * math.cos(th) * s.n, "N")
    ph.force(c, blk.side("bottom") + 0.2 * s.u, G * math.sin(th) * s.u, "f")
