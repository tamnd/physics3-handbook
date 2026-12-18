"""M1, Chapter 2, fig:exr-roundabout.

A car moves counterclockwise on a circle at 12 m/s. Its acceleration has the size 4.0 m/s^2 and makes 40 degrees with
the line to the centre, pointing backward: the car slows down. The answer: v^2/r = 4.0 cos 40 = 3.06 m/s^2, so
r = 47.0 m, and dv/dt = -4.0 sin 40 = -2.57 m/s^2.
"""

import math

import numpy as np

from phb.figlib import HALF, figure

V, A, PHI = 12.0, 4.0, 40.0
AC = A * math.cos(math.radians(PHI))
assert abs(V * V / AC - 47.0) < 0.05 and abs(A * math.sin(math.radians(PHI)) - 2.57) < 0.005
RD, T, S = 2.2, math.radians(20), 0.3

ALT = ("Part of a circular road with its centre to the left. A car on the road moves upward, counterclockwise, as "
       "the velocity arrow shows. The acceleration arrow points from the car toward the inside and backward, at 40 "
       "degrees from the dashed line to the centre.")


@figure("m1-02-exr-roundabout", size=(HALF, 2.5), alt=ALT)
def roundabout(c):
    o = np.array([0.0, 0.0])
    c.arc(o, RD, -40, 80, color="ink", width=0.8)
    c.point(o, None, r=1.2)
    rh = np.array([math.cos(T), math.sin(T)])
    th = np.array([-math.sin(T), math.cos(T)])
    p = RD * rh
    c.helper(p, o)
    c.arrow(p, p + 1.0 * th, color="ink", width=0.9, label=r"\mathbf{v}", pos="right")
    ph = math.radians(PHI)
    adir = -math.cos(ph) * rh - math.sin(ph) * th
    tip = p + S * A * adir
    c.arrow(p, tip, color="accent", width=1.2, label=r"\mathbf{a}", pos="below")
    c.angle(p, o, tip, label=r"40^\circ", r=22)
    c.point(p, None)
