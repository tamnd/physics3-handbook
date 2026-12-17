"""M1, Chapter 6, exr:coaster-friction-start. A coaster train starts from rest at the height h and runs through a loop
of radius R = 5.0 m. Friction and the air take 10 percent of the energy m g h before the top of the loop."""

import math

from _m1_06 import ground

from phb.figlib import HALF, figure, style, tint

R = 1.0
H = 2.78

ALT = ("A track drops from a start at the height h, marked with a question mark, down to the floor and into a loop of "
       "radius R equal to 5.0 metres. A small train sits at the start.")


@figure("m1-06-exr-coaster-friction-start", size=(HALF, 2.0), alt=ALT)
def start(c):
    ground(c, -3.4, 1.6, 0.0)
    ramp = [(-3.0 + 3.0 * s, H * (1 - s) ** 2) for s in [i / 80 for i in range(81)]]
    c.path(ramp, color="ink", width=style.CURVE)
    c.circle((0.0, R), R, color="ink", width=style.CURVE)
    c.segment((0.0, 0.0), (1.4, 0.0), color="ink", width=style.CURVE)
    c.circle((-2.9, H * (1 - 0.1 / 3.0) ** 2 + 0.12), 0.12, color="ink", width=style.VECTOR,
             fill=tint("accent", 0.5))
    c.arrow((-3.25, 0.0), (-3.25, H), color="ink", width=style.CTRL, both=True, label=r"h = ?", pos="left", at=0.5)
    c.point((0.0, R))
    c.segment((0.0, R), (R * math.cos(math.radians(40)), R + R * math.sin(math.radians(40))), color="ink",
              width=style.CTRL)
    c.label((0.4, R + 0.3), r"R", pos="below right", size="footnotesize")
