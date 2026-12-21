"""A1, Chapter 1, fig:sky-parallel. Two observers O1 and O2 on the Earth look at the same star. The star is so far
away that the two lines of sight are parallel; each makes its own angle with the local horizon, so the star stands
at the altitude h1 = 60 degrees for one observer and h2 = 30 degrees for the other.

Not to scale: the nearest star is about 4e16 m away, more than 1e9 times the size of the Earth (1.3e7 m), so the
two lines of sight differ in direction by less than 1e-9 rad, as the text says.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

D = 60.0                                  # the direction to the star, degrees from the page x axis
OBS = ((30.0, "O_1", "h_1"), (120.0, "O_2", "h_2"))
d = np.array([math.cos(math.radians(D)), math.sin(math.radians(D))])


def alt(theta):
    """The altitude of the star for an observer at the angle theta on the circle of the Earth."""
    n = np.array([math.cos(math.radians(theta)), math.sin(math.radians(theta))])
    return 90.0 - math.degrees(math.acos(float(n @ d)))


assert abs(alt(30.0) - 60.0) < 1e-9 and abs(alt(120.0) - 30.0) < 1e-9
assert 4e16 / 1.3e7 > 1e9                  # the nearest star against the size of the Earth

ALT = ("A circle is the Earth, with two observers O1 and O2 on it. Each stands on a thick line, the local horizon, "
       "which touches the circle. From each observer an arrow goes up to the right toward the same far star, and "
       "the two arrows are parallel. The arrow from O1 makes the angle h1, 60 degrees, with its horizon, and the "
       "arrow from O2 the smaller angle h2, 30 degrees, with its own. The drawing is not to scale.")


@figure("a1-01-parallel", size=(WIDE, 2.7), alt=ALT)
def parallel(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.point((0, 0), r=1.2, color="muted")
    c.text((0, -0.35), "Earth", color="muted")
    for th, name, h in OBS:
        n = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
        o = n.copy()
        t = d - (d @ n) * n
        t /= np.linalg.norm(t)
        c.segment((0, 0), o, color="muted", width=0.4, dash="dashed")
        c.path([o - 0.55 * t, o + 0.55 * t], color="ink", width=k.HORIZON)
        c.arrow(o, o + 1.5 * d, color="accent", width=1.2)
        if t[0] * d[1] - t[1] * d[0] > 0:          # the arc goes counterclockwise from its first ray
            c.angle(o, o + t, o + d, r=32)
        else:
            c.angle(o, o + d, o + t, r=32)
        mid = (t + d) / np.linalg.norm(t + d)
        c.label(o + 0.6 * mid, h, pos="center", halo=True)
        c.point(o, r=1.8)
        free = d - t                                # between the arrow and the far half of the horizon
        c.label(o, name, pos=math.degrees(math.atan2(free[1], free[0])), gap=3)
        c.text(o - 0.55 * t, "horizon", pos=th - 90 if th < 90 else th + 90, gap=2, color="muted")
    c.text((0.75, 2.45), "to the same star, more than $10^9$ Earth sizes away", color="accent")
    k.not_to_scale(c, (-1.6, -1.0))
