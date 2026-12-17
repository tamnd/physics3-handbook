"""M1, Chapter 5, fig:prob-cone. A solid cone of height h and base radius R, cut into thin discs."""

import math

from phb.figlib import HALF, figure, tint

from _m1_05 import cm_mark

ALT = ("A solid cone with its base on the floor, base radius R and height h. A thin disc at height y has radius "
       "R(1 - y/h) and thickness dy. The centre of mass lies on the axis at height h/4.")


@figure("m1-05-prob-cone", size=(HALF, 2.2), alt=ALT)
def cone(c):
    R, h = 1.8, 3.6
    c.region([(-R, 0), (R, 0), (0, h)], color="accent", k=0.85, edge="accent")
    pts = [(R * math.cos(math.pi * i / 40), -0.3 * math.sin(math.pi * i / 40)) for i in range(41)]
    c.path(pts, color="accent", width=0.8)
    y, dy = 1.9, 0.2
    r0, r1 = R * (1 - y / h), R * (1 - (y + dy) / h)
    c.polygon([(-r0, y), (r0, y), (r1, y + dy), (-r1, y + dy)], color="ink", fill=tint("accent", 0.55), width=0.6)
    c.segment((0, 0), (0, h), color="muted", dash="dashed", width=0.4)
    cm_mark(c, (0, h / 4), r=0.12)
    c.label((r0 + 0.05, y + dy / 2), "\\mathrm{d}y", pos="right")
    c.brace((R + 0.3, h), (R + 0.3, 0), "h")
    c.brace((-0.45, 0), (-0.45, h / 4), "h/4")
    c.label((R / 2, -0.35), "R", pos="below")
    c.segment((0, 0), (R, 0), color="ink", width=0.5)
