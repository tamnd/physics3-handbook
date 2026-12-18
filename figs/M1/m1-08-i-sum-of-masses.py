"""M1, Chapter 8, fig:i-sum-of-masses. A rigid body cut into small pieces, seen along the axis. Each piece of mass m_i
moves on a circle of radius r_i about the axis with the speed omega r_i, so it brings m_i r_i^2 to the moment of
inertia. Pieces far from the axis count much more than pieces near it."""

import math

from _m1_08 import axis_dot, turn_arrow

from phb.figlib import HALF, figure, style, tint

ALT = ("A flat body of irregular shape seen along the axis, which is a dot at O. Three small pieces m1, m2 and m3 lie "
       "at distances r1, r2 and r3 from the axis; a dashed circle through each piece shows its path. Each piece has a "
       "velocity arrow at right angles to its radius, longer for the pieces far from the axis.")

SHAPE = [(-1.3, -0.6), (-0.4, -1.2), (0.9, -1.0), (1.6, -0.2), (1.3, 0.9), (0.2, 1.3), (-1.0, 1.0), (-1.6, 0.3)]
PIECES = [(0.55, 30.0), (1.05, 150.0), (1.35, 285.0)]
K = 0.42


@figure("m1-08-i-sum-of-masses", size=(HALF, 2.6), alt=ALT)
def pieces(c):
    o = (0.0, 0.0)
    c.polygon(SHAPE, fill=tint("muted", 0.88), color="ink", width=style.VECTOR)
    for i, (r, a) in enumerate(PIECES, start=1):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        p = (r * u[0], r * u[1])
        c.circle(o, r, color="muted", width=style.CONSTR, dash="dashed")
        c.segment(o, p, color="ink", width=style.CTRL)
        c.label((0.5 * p[0], 0.5 * p[1]), f"r_{i}", pos=a + 90)
        c.circle(p, 0.08, color="ink", width=style.VECTOR, fill=tint("accent", 0.4))
        c.label(p, f"m_{i}", pos=a, gap=4)
        c.arrow(p, (p[0] - K * r * u[1], p[1] + K * r * u[0]), color="accent", width=style.VECTOR)
    axis_dot(c, o, label="O", pos="below left")
    turn_arrow(c, o, 1.95, 60, 110, label=r"\omega", pos="above")
