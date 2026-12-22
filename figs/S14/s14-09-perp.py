"""S14, Chapter 9, fig:wgt-perp (sec:wgt-normal). The normal force is perpendicular to the surface that exerts it.
(a) A box on a level table: the normal force of the table points up. (b) A hand pressed flat on a wall: the normal
force of the wall points sideways, away from the wall. (c) A box on a slope of 25 degrees: the normal force of the
slope points up and away from it, at a tilt. Each arrow starts at the middle of the contact and has a right-angle mark
there. No numbers; the angle of the slope is not marked.
"""

import numpy as np

from _s14_09a import hand

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 0.6                       # the length of each normal force

ALT = ("Three panels. (a) A box on a level hatched surface, with an arrow straight up from the middle of its base, "
       "marked normal force. (b) A hand pressed flat on a hatched wall on its right, with an arrow from the wall "
       "pointing left through the hand, marked normal force. (c) A box on a slope that rises to the right, with an "
       "arrow from the middle of its base pointing up and to the left, perpendicular to the slope, marked normal "
       "force. A small square at the foot of each arrow marks the right angle.")


def normal(c, p, n, u, pos):
    p, n, u = np.asarray(p, float), np.asarray(n, float), np.asarray(u, float)
    tip = ph.force(c, tuple(p), tuple(L * n), kind="normal")
    c.right_angle(tuple(p), tuple(p + u), tuple(p + n))
    c.text(tuple(tip), "normal force", pos=pos, gap=3, color="series3")


@figure("s14-09-perp", size=(5.3, 1.8), panels=3, alt=ALT)
def perp(a, b, c):
    a.caption = "on a table"
    ph.ground(a, -0.5, 0.5, 0.0)
    ph.block(a, (0.0, 0.15), w=0.4, h=0.3)
    normal(a, (0.0, 0.0), (0.0, 1.0), (1.0, 0.0), "above")

    b.caption = "on a wall"
    ph.wall(b, 0.0, -0.3, 0.6, side="right")
    hand(b, (0.0, 0.15), turn="right", size=0.9)
    normal(b, (0.0, 0.15), (-1.0, 0.0), (0.0, 1.0), "left")

    c.caption = "on a slope"
    s = ph.incline(c, foot=(-0.6, 0.0), base=1.2, angle=25.0, label=None)
    ph.block_on(c, s, 0.7, w=0.36, h=0.24)
    normal(c, s.at(0.7), s.n, s.u, "above")
