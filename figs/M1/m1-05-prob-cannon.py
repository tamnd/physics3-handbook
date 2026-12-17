"""M1, Chapter 5, fig:prob-cannon. A cannon on a level track fires a ball at 30 degrees above the horizontal."""

import math

from phb.figlib import HALF, figure, tint

from _m1_05 import ball, ground

ALT = ("A cannon on wheels stands on a level track. Its barrel points 30 degrees above the horizontal. The ball "
       "leaves the barrel with speed v along the barrel, and the cannon rolls back to the left with speed v_c.")


@figure("m1-05-prob-cannon", size=(HALF, 1.6), alt=ALT)
def cannon(c):
    ground(c, -0.6, 4.6, 0.0)
    a = math.radians(30)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    base = (1.2, 0.55)
    L, r = 1.8, 0.2
    pts = [(base[0] + s * nx * r + t * ux * L, base[1] + s * ny * r + t * uy * L) for s, t in
           ((1, 0), (1, 1), (-1, 1), (-1, 0))]
    c.polygon(pts, color="series1", fill=tint("series1", 0.6))
    c.polygon([(0.5, 0.3), (1.9, 0.3), (1.6, 0.75), (0.8, 0.75)], color="series1", fill=tint("series1", 0.8))
    for wx in (0.75, 1.65):
        c.circle((wx, 0.25), 0.25, color="ink", width=0.6, fill=tint("ink", 0.55))
    tip = (base[0] + ux * (L + 0.35), base[1] + uy * (L + 0.35))
    ball(c, tip, 0.13, color="series2")
    c.arrow((tip[0] + 0.2 * ux, tip[1] + 0.2 * uy), (tip[0] + 1.3 * ux, tip[1] + 1.3 * uy), color="series2",
            width=1.2, label="v", pos="above left")
    c.arrow((0.3, 1.05), (-0.5, 1.05), color="series1", width=1.2, label="v_c", pos="above")
    c.segment((base[0], base[1]), (base[0] + 1.2, base[1]), color="muted", dash="dashed", width=0.4)
    c.angle(base, (base[0] + 1, base[1]), (base[0] + ux, base[1] + uy), label="30^\\circ", r=22)
