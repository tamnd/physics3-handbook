"""M1, Chapter 13, problem figure fig:exr-car-curve. A car seen from behind takes a level curve to the left at 15 m/s
on a radius of 50 m. A small toy hangs on a string from the mirror; in the frame of the car it hangs at the angle
theta from the vertical."""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import ground

ALT = ("A car seen from behind on a level road. The centre of the curve is to the left, shown by an arrow. Inside the "
       "car a toy hangs on a string from the top; the string leans to the right, away from the centre, by the angle "
       "theta from a dashed vertical line.")

TH = math.radians(24.65)


@figure("m1-13-exr-car-curve", size=(HALF, 2.1), alt=ALT)
def car(c):
    ground(c, -2.0, 2.0, 0.0)
    c.rounded_rect(-1.4, 0.3, 1.4, 1.2, 0.12, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    c.path([(-1.1, 1.2), (-0.85, 1.95), (0.85, 1.95), (1.1, 1.2)], color="ink", width=style.VECTOR,
           fill=tint("muted", 0.95))
    for x in (-1.0, 1.0):
        c.rounded_rect(x - 0.28, 0.0, x + 0.28, 0.32, 0.06, color="ink", width=style.CTRL, fill=tint("ink", 0.55))
    top = (0.0, 1.9)
    L = 0.55
    bob = (top[0] + L * math.sin(TH), top[1] - L * math.cos(TH))
    c.helper(top, (0.0, top[1] - L - 0.1))
    c.segment(top, bob, color="ink", width=style.CTRL)
    c.circle(bob, 0.07, color="accent", width=style.CTRL, fill=tint("accent", 0.55))
    c.angle(top, (0.0, 0.0), bob, "\\theta", r=16)
    c.arrow((-1.6, 2.3), (-2.0, 2.3), color="ink", width=style.CTRL)
    c.text((-0.6, 2.3), "to the centre", pos="center")
