"""M1, Chapter 2, fig:circular-velocity-triangle.

Left: a body on a circle at two places 35 degrees apart, with velocities v1 and v2 of the same length, each at right
angles to its radius. Right: v1 and v2 tail to tail; the angle between them is the same 35 degrees, and dv = v2 - v1
points along the inward radius through the middle of the arc (at 87.5 + 180 degrees).
"""

import math

import numpy as np

from phb.figlib import FULL, figure

R, V = 2.0, 1.5
T1, T2 = 70.0, 105.0


def unit(d):
    return np.array([math.cos(math.radians(d)), math.sin(math.radians(d))])


V1, V2 = V * unit(T1 + 90), V * unit(T2 + 90)
DV = V2 - V1
assert abs(math.degrees(math.atan2(DV[1], DV[0])) % 360 - ((T1 + T2) / 2 + 180)) < 1e-9
assert abs(np.linalg.norm(DV) - 2 * V * math.sin(math.radians((T2 - T1) / 2))) < 1e-12

ALT = ("Left: a circle with its centre, two radii 35 degrees apart, and at their ends two velocity arrows of equal "
       "length along the circle. Right: the same two arrows drawn from one point, 35 degrees apart; a third arrow, "
       "delta v, joins the tip of v1 to the tip of v2 and points down, toward where the centre of the circle was.")


@figure("m1-02-circular-velocity-triangle", size=(FULL - 0.5, 2.4), alt=ALT)
def velocity_triangle(c):
    o = np.array([0.0, 0.0])
    c.arc(o, R, 40, 140, color="muted", width=0.6)
    c.point(o, None, r=1.2)
    p1, p2 = R * unit(T1), R * unit(T2)
    c.segment(o, p1, color="muted", width=0.5)
    c.segment(o, p2, color="muted", width=0.5)
    c.angle(o, p1, p2, label=r"\Delta\theta", r=30)
    c.arrow(p1, p1 + V1, color="accent", width=1.1, label=r"\mathbf{v}_1", pos="above")
    c.arrow(p2, p2 + V2, color="accent", width=1.1, label=r"\mathbf{v}_2", pos="left")
    c.point(p1, None)
    c.point(p2, None)
    q = np.array([5.0, 1.6])
    c.arrow(q, q + V1, color="accent", width=1.1, label=r"\mathbf{v}_1", pos="above")
    c.arrow(q, q + V2, color="accent", width=1.1, label=r"\mathbf{v}_2", pos="below right")
    c.angle(q, q + V1, q + V2, label=r"\Delta\theta", r=16)
    c.arrow(q + V1, q + V2, color="ink", width=1.1, label=r"\Delta\mathbf{v}", pos="left", at=0.5)
