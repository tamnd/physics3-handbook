"""S15, Chapter 3, fig:kpe-exr-window (exr:kpe-window). Nam's three throws from a window 6.0 m above the yard, one
unit of the drawing for each metre (WI_* and wi_path of _s15_03c.py): a wall hatched on its left with a window sill,
the ball at the window, open arrows of the three launch velocities (straight up, level, 30 degrees below the level),
and the three dashed paths to the yard. The path straight up is drawn up to its top, 8.50 m above the yard, and back
down beside the wall. A double arrow gives the 6.0 m. No bars (the reader draws those).
"""

import math

from _s15_03a import open_arrow
from _s15_03c import WI_H, WI_TOP, WI_V, wi_path

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (WI_H, WI_V) == (6.0, 7.0) and f"{WI_TOP:.2f}" == "8.50"

ALT = ("A wall stands at the left of a yard. A ball sits at a window in the wall, 6.0 m above the yard. Three open "
       "arrows leave the ball: one straight up, one level to the right, and one 30 degrees below the level. Dashed "
       "paths follow each throw to the yard. The path straight up rises about 2.5 m above the window and falls back "
       "beside the wall. The level throw lands farthest from the wall, and the throw 30 degrees down lands between.")

X = 0.35   # the ball at the window, its distance from the wall


@figure("s15-03-exr-window", size=(4.0, 3.2), alt=ALT)
def window(c):
    ph.wall(c, 0.0, 0.0, WI_TOP + 0.6, side="left")
    ph.ground(c, 0.0, 9.2, 0.0)
    c.path([(0.0, WI_H - 0.12), (0.6, WI_H - 0.12)], color="ink", width=style.VECTOR)
    for th in (90.0, 0.0, -30.0):
        pts = [(X + x, y) for x, y in wi_path(th)]
        if th == 90.0:
            top = max(y for _, y in pts)
            c.path([(X + 0.25, WI_H + 0.1), (X + 0.25, top)], color="muted", width=style.CONSTR, dash="dashed")
            c.path([(X + 0.25, top), (X + 0.25, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
        else:
            c.path(pts, color="muted", width=style.CONSTR, dash="dashed")
    ph.ball(c, (X, WI_H), r=0.13, fill="muted", k=0.7)
    L = 1.0
    open_arrow(c, (X, WI_H + 0.17), (X, WI_H + 0.17 + L), w=0.05, head=0.25)
    open_arrow(c, (X + 0.17, WI_H), (X + 0.17 + L, WI_H), w=0.05, head=0.25)
    u = (math.cos(math.radians(-30)), math.sin(math.radians(-30)))
    p0 = (X + 0.17 * u[0], WI_H + 0.17 * u[1])
    open_arrow(c, p0, (p0[0] + L * u[0], p0[1] + L * u[1]), w=0.05, head=0.25)
    c.arc((X, WI_H), 1.55, -30, 0, color="ink", width=style.CONSTR)
    c.label((X + 1.55 * math.cos(math.radians(-15)), WI_H + 1.55 * math.sin(math.radians(-15))), r"30^\circ",
            pos="right", gap=2)
    c.label((X + 0.2, WI_H + 0.9), r"7.0\,\mathrm{m/s}", pos="right", gap=4)
    ph.dimension(c, (-0.9, 0.0), (-0.9, WI_H), r"6.0\,\mathrm{m}")
    c.text((8.9, 0.15), "yard", pos="above left")
