"""S15, Chapter 8, fig:cmo-box (ex:cmo-box). A uniform cabinet 0.40 m wide and 1.20 m tall, tilted to the right about
its bottom right edge and let go. The weight acts at the centre, and a dashed plumb line goes on from it to the floor.
(a) Tilted by 10 degrees: the line meets the floor on the near side of the edge, and the cabinet falls back. (b)
Tilted by the angle theta = 18.4 degrees of the example: the line passes through the edge. (c) Tilted by 28 degrees:
the line meets the floor beyond the edge, and the cabinet tips over. All panels share one scale.
"""

import math

from _s15_08b import BX_DEG, BX_H, BX_W, floor, weight

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

ANGLES = (10.0, BX_DEG, 28.0)
VIEW = (-0.75, 0.7, -0.12, 1.3)

ALT = ("Three panels drawn to the same scale, each with a tall narrow box standing on its bottom right corner on a "
       "floor, tilted to the right. A centre of mass sign sits at the middle of the box, a solid arrow in the accent "
       "colour points straight down from it, and a dashed line goes on from the arrow to the floor. (a) A small "
       "tilt; the arrow is marked F g, and the dashed line meets the floor to the left of the corner. (b) A larger "
       "tilt; a dashed vertical line rises from the corner, the angle between it and the right side of the box is "
       "marked theta, and the dashed line from the centre comes down onto the corner. (c) A still larger tilt; the "
       "dashed line meets the floor to the right of the corner.")


def turn(p, deg):
    c, s = math.cos(math.radians(-deg)), math.sin(math.radians(-deg))
    return (c * p[0] - s * p[1], s * p[0] + c * p[1])


def panel(c, deg, first=False, mark=False):
    c.view(*VIEW)
    floor(c, VIEW[0] + 0.05, VIEW[1] - 0.05)
    corners = [turn(p, deg) for p in ((-BX_W, 0.0), (0.0, 0.0), (0.0, BX_H), (-BX_W, BX_H))]
    c.polygon(corners, fill="light", color="ink", width=style.CURVE)
    cm = turn((-BX_W / 2, BX_H / 2), deg)
    tip = weight(c, cm, 0.3, "F_g" if first else None, side="left")
    c.path([tip, (tip[0], 0.0)], color="muted", width=style.CTRL, dash="dashed")
    ph.cm_mark(c, cm, r=0.045)
    c.point((0.0, 0.0), r=1.8)
    if mark:
        c.path([(0.0, 0.0), (0.0, 0.5)], color="muted", width=style.CTRL, dash="dashed")
        c.angle((0.0, 0.0), corners[2], (0.0, 0.5), r"\theta", r=26)


@figure("s15-08-box", size=(4.6, 1.9), panels=3, alt=ALT)
def fig(a, b, c):
    a.caption = "falls back"
    b.caption = "tipping point"
    c.caption = "tips over"
    panel(a, ANGLES[0], first=True)
    panel(b, ANGLES[1], mark=True)
    panel(c, ANGLES[2])
