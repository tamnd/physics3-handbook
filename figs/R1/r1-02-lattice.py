"""R1, Chapter 2, fig:pst-lattice. A frame of reference as a lattice of rods with a clock at each corner, after
Taylor and Wheeler (1992), drawn in an oblique view: 4 by 3 by 3 corners. A spark at the dot is an event; the clock
nearest to it records its time.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

NX, NY, NZ = 4, 3, 3
SPARK = (2.75, 1.48, 1.0)         # the event, nearest to the corner (3, 1, 1); its dot lies clear of every rod
NEAR = (3, 1, 1)


def P(x, y, z):
    """The oblique view: depth z goes up and to the right."""
    return (x + 0.5 * z, y + 0.32 * z)


ALT = ("A lattice of straight rods in three directions, drawn in perspective, with a small clock face at every "
       "corner where the rods meet. A dot inside the lattice marks a spark, an event, and an arrow points from it to "
       "the nearest clock, which records the time of the event.")


def clock(c, p, r=0.1):
    x, y = p
    c.circle(p, r, color="ink", width=style.CONSTR, fill="white")
    c.segment(p, (x, y + 0.7 * r), color="ink", width=style.CONSTR)
    c.segment(p, (x + 0.5 * r, y + 0.2 * r), color="ink", width=style.CONSTR)


@figure("r1-02-lattice", size=(WIDE, 2.6), alt=ALT)
def lattice(c):
    for z in range(NZ - 1, -1, -1):
        col = "muted" if z else "ink"
        for y in range(NY):
            c.segment(P(0, y, z), P(NX - 1, y, z), color=col, width=style.CONSTR)
        for x in range(NX):
            c.segment(P(x, 0, z), P(x, NY - 1, z), color=col, width=style.CONSTR)
    for x in range(NX):
        for y in range(NY):
            c.segment(P(x, y, 0), P(x, y, NZ - 1), color="muted", width=style.CONSTR)
    for z in range(NZ - 1, -1, -1):
        for x in range(NX):
            for y in range(NY):
                clock(c, P(x, y, z))
    s = P(*SPARK)
    c.point(s, color="accent", r=3.0)
    c.text(s, "event", pos="above right", color="accent", gap=3, halo=True)
    near = P(*NEAR)
    dx, dy = near[0] - s[0], near[1] - s[1]
    n = math.hypot(dx, dy)
    c.arrow(s, (near[0] - 0.13 * dx / n, near[1] - 0.13 * dy / n), color="accent", width=style.VECTOR)
    c.text(P(NX - 1, 0, 0), "clock", pos="below right", gap=6)
    c.text(P(1.5, 0, 0), "rod", pos="below", gap=4)
