"""M1, Chapter 2, fig:circular-changing-speed.

A body on a circle of radius 20 m at 10 m/s, speeding up at dv/dt = 3.0 m/s^2. The acceleration has the part
v^2/r = 5.0 m/s^2 toward the centre and the part 3.0 m/s^2 along theta-hat; its size is 5.83 m/s^2, at 31.0 degrees
ahead of the inward radius. The acceleration arrows are to scale (1 m/s^2 is 0.25 units).
"""

import math

import numpy as np

from phb.figlib import HALF, figure

RM, V, AT = 20.0, 10.0, 3.0
AC = V * V / RM
A = math.hypot(AC, AT)
ANG = math.degrees(math.atan2(AT, AC))
assert abs(AC - 5.0) < 1e-12 and abs(A - 5.83) < 0.005 and abs(ANG - 31.0) < 0.05
RD, S, T = 2.4, 0.25, math.radians(50)

ALT = ("A circle with its centre and a body on it, up and to the right. A velocity arrow points along the circle, "
       "counterclockwise. From the body a longer grey arrow points to the centre and a shorter grey arrow points "
       "along the motion. Their sum, the acceleration a, points inward and forward, at 31 degrees from the line to "
       "the centre.")


@figure("m1-02-circular-changing-speed", size=(HALF, 2.6), alt=ALT)
def changing_speed(c):
    o = np.array([0.0, 0.0])
    c.circle(o, RD, color="muted", width=0.6)
    c.point(o, None, r=1.2)
    rh = np.array([math.cos(T), math.sin(T)])
    th = np.array([-math.sin(T), math.cos(T)])
    p = RD * rh
    c.helper(p, o)
    c.arrow(p, p + 1.1 * th, color="ink", width=0.9, label=r"\mathbf{v}", pos="above")
    pc = p - S * AC * rh
    pt = p + S * AT * th
    tip = p + S * (AT * th - AC * rh)
    c.arrow(p, pc, color="muted", width=0.7, label=r"v^2/r", pos="below right")
    c.arrow(p, pt, color="muted", width=0.7)
    c.label(p + 0.5 * (pt - p), r"\mathrm{d}v/\mathrm{d}t", pos="above right", color="muted")
    c.helper(pc, tip)
    c.helper(pt, tip)
    c.arrow(p, tip, color="accent", width=1.2, label=r"\mathbf{a}", pos="left")
    c.angle(p, tip, pc, label=r"31^\circ", r=20)
    c.point(p, None)
