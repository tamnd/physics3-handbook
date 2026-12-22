"""S14, Chapter 10, fig:frc-rolling-wheel (sec:frc-roads). A wheel of radius R rolls to the right without slipping, at
the speed v. Three panels, each with the wheel and the velocities (open arrows, one length L for the speed v) of three
points: the top of the rim, the axle and the bottom of the rim. (a) Carried forward: each point moves with v forward.
(b) Turning: the top of the rim moves with v forward, the bottom with v backward, the axle not at all (a curved arrow
shows the turning, clockwise). (c) Rolling, the sum: 2v at the top, v at the axle, zero at the bottom, where the tyre
touches the road. No numbers: the drawing is to scale in v only.
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_10b import wheel_plain

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.42                     # the radius of the wheel
L = R                        # the length of the arrow of the speed v (the rim turns at v)

ALT = ("Three panels, each a wheel seen from the side with a dot at the top of its rim, at its axle and at the bottom "
       "of its rim. (a) Carried forward: three arrows of the same length point to the right, one from each dot, each "
       "marked v. (b) Turning: a curved arrow beside the left side of the wheel turns clockwise. From the top dot an "
       "arrow points to the right, marked v, and from the bottom dot an arrow of the same length points to the left, "
       "marked v. The axle has no arrow. (c) Rolling: the wheel stands on hatched ground. From the top dot an arrow "
       "twice as long points to the right, marked 2v. From the axle an arrow points to the right, marked v. The bottom "
       "dot touches the ground and has no arrow, and the words at rest are written below the ground.")

TOP, MID, BOT = np.array([0.0, 2 * R]), np.array([0.0, R]), np.array([0.0, 0.0])


def vel(c, p, k, text):
    """The velocity k v (k = 1, 2 or -1) at the point p, with its label beyond the tip."""
    q = p + (k * L, 0.0)
    open_arrow(c, p, q, w=0.03, head=0.12)
    c.label(tuple(q), text, pos="right" if k > 0 else "left", gap=4, color="accent")


def base(c):
    c.view(-0.75, 1.25, -0.5, 1.25)
    wheel_plain(c, MID, R)
    for p in (TOP, MID, BOT):
        c.point(tuple(p), r=1.8)


@figure("s14-10-rolling-wheel", size=(5.3, 1.75), panels=3, aspect="equal", alt=ALT)
def rolling_wheel(a, b, c):
    a.caption = "carried forward"
    base(a)
    for p in (TOP, MID, BOT):
        vel(a, p, 1, "v")

    b.caption = "turning"
    base(b)
    b.arc(tuple(MID), R + 0.12, 145, 215, color="ink", width=style.CTRL, arrow="<-")
    vel(b, TOP, 1, "v")
    vel(b, BOT, -1, "v")

    c.caption = "rolling"
    base(c)
    ph.ground(c, -0.6, 0.6, 0.0)
    vel(c, TOP, 2, "2v")
    vel(c, MID, 1, "v")
    c.text((0.0, -0.17), "at rest", pos="below", gap=2)
