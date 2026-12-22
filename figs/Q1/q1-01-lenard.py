"""Q1, Chapter 1, fig:cri-lenard. The idea of Lenard's apparatus of 1902, a sketch, not his drawing: light through
a quartz window frees electrons from a plate; a battery of variable voltage makes the collector negative and slows
them; a meter reads the current."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A sketch of a glass vacuum tube. Light enters from the left through a quartz window and falls on a metal"
       " plate. Electrons leave the plate and fly to a collector on the right. A battery with a variable voltage"
       " V and a current meter are connected between the plate and the collector, with the collector negative, "
       "so that the voltage slows the electrons.")

PLATE_X, COLL_X, WIRE_Y = -1.35, 1.35, -1.75


@figure("q1-01-lenard", size=(WIDE, 2.4), alt=ALT)
def lenard(c):
    c.rounded_rect(-2.2, -0.9, 2.2, 0.9, 0.4, color="ink", width=style.VECTOR)
    c.polygon([(-2.28, -0.35), (-2.12, -0.35), (-2.12, 0.35), (-2.28, 0.35)], fill="accent!15", color="accent",
              width=style.CTRL)
    c.text((-2.3, 0.45), "quartz window", pos="above left")
    for y in (-0.22, 0.0, 0.22):
        pts = [(-3.55 + 1.05 * s / 40, y + 0.05 * math.sin(2 * math.pi * 4 * s / 40)) for s in range(41)]
        c.path(pts[:-3], color="accent", width=style.CTRL)
        c.arrow(pts[-4], (-2.32, y), color="accent", width=style.CTRL)
    c.text((-3.0, -0.35), "light", pos="below")
    c.polygon([(PLATE_X - 0.08, -0.6), (PLATE_X + 0.08, -0.6), (PLATE_X + 0.08, 0.6), (PLATE_X - 0.08, 0.6)],
              fill="ink", color="ink", width=style.CTRL)
    c.polygon([(COLL_X - 0.08, -0.6), (COLL_X + 0.08, -0.6), (COLL_X + 0.08, 0.6), (COLL_X - 0.08, 0.6)],
              fill="muted", color="ink", width=style.CTRL)
    c.text((PLATE_X + 0.15, 0.6), "plate", pos="above right")
    c.text((COLL_X - 0.15, 0.6), "collector", pos="above left")
    for y0, y1 in ((-0.3, -0.42), (0.0, 0.05), (0.3, 0.45)):
        c.point((PLATE_X + 0.3, y0), color="ink", r=1.8)
        c.arrow((PLATE_X + 0.42, y0), (PLATE_X + 1.6, y1), color="ink", width=style.CTRL)
    c.text((0.35, 0.0), "electrons", pos="right")
    ph.wire(c, [(PLATE_X, -0.6), (PLATE_X, WIRE_Y), (-1.1, WIRE_Y)])
    ph.meter(c, (-1.1, WIRE_Y), (-0.45, WIRE_Y), kind="A")
    ph.battery(c, (0.75, WIRE_Y), (-0.45, WIRE_Y), label="V")
    c.arrow((-0.05, WIRE_Y - 0.3), (0.35, WIRE_Y + 0.3), color="ink", width=style.CTRL)
    ph.wire(c, [(0.75, WIRE_Y), (COLL_X, WIRE_Y), (COLL_X, -0.6)])
    c.label((COLL_X + 0.1, -0.75), "-", pos="right")
