"""M1, Chapter 8, fig:exr-ball-loop. A small ball rolls from rest at the height h down a track and round a loop of radius
R. For a solid ball that rolls without slipping, the least height is h = 2.7 R (exr:ball-loop): the top of the loop
needs v^2 = g R, and the ball keeps 2/7 of its kinetic energy in its turn, so g h = 2 g R + (7/10) g R."""

import math

from _m1_08 import ground, wheel

from phb.figlib import WIDE, figure, style

R = 1.0
H = 2.7 * R
assert abs(2 * R + 0.7 * R - H) < 1e-12

ALT = ("A track starts high on the left, curves down to the floor, and runs into a vertical circular loop of radius "
       "R on the right. A small ball sits at the start of the track at the height h above the bottom of the loop, "
       "marked with a dimension line. The radius R of the loop is marked from its centre.")


@figure("m1-08-exr-ball-loop", size=(WIDE * 0.6, 1.9), alt=ALT)
def loop(c):
    ground(c, -3.6, 1.6, y=-0.08)
    pts = []
    for i in range(41):
        x = -3.0 + 3.0 * i / 40
        y = H * (1 - math.sin(math.pi / 2 * i / 40)) ** 2
        pts.append((x, y))
    c.path(pts, color="ink", width=style.CURVE)
    o = (0.0, R)
    c.arc(o, R, -90, 265, color="ink", width=style.CURVE)
    c.segment((0.0, 0.0), (0.9, 0.0), color="ink", width=style.CURVE)
    c.point(o, r=1.2)
    c.segment(o, (o[0] + R * 0.7071, o[1] + R * 0.7071), color="ink", width=style.CTRL)
    c.label((o[0] + 0.35, o[1] + 0.35), "R", pos="above left")
    wheel(c, (-3.0, H + 0.12), 0.12, kind="ball")
    c.arrow((-3.45, 0.0), (-3.45, H), color="ink", width=style.CTRL, both=True, label="h", pos="left", at=0.5)
    c.helper((-3.45, H), (-3.15, H))
