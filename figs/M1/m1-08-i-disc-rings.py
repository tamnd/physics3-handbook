"""M1, Chapter 8, fig:i-disc-rings. A uniform disc of mass M and radius R, seen along its axis, cut into thin rings. The
ring of radius r and width dr has the area 2 pi r dr and the mass (M / pi R^2) 2 pi r dr; all its mass is at the
distance r from the axis. The sum of the rings gives I = M R^2 / 2."""

import math

from _m1_08 import axis_dot

from phb.figlib import HALF, figure, style, tint

ALT = ("A disc of radius R seen along its axis, which is a dot at the centre. A thin ring of radius r and width dr is "
       "shaded. All the mass of the ring is at the same distance r from the axis.")

R = 1.6


@figure("m1-08-i-disc-rings", size=(HALF, 2.4), alt=ALT)
def rings(c):
    o = (0.0, 0.0)
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    r, dr = 1.0, 0.16
    n = 120
    outer = [((r + dr) * math.cos(2 * math.pi * i / n), (r + dr) * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    inner = [(r * math.cos(-2 * math.pi * i / n), r * math.sin(-2 * math.pi * i / n)) for i in range(n + 1)]
    c.polygon(outer + inner, fill=tint("accent", 0.4), color=None)
    c.circle(o, r, color="accent", width=style.CTRL)
    c.circle(o, r + dr, color="accent", width=style.CTRL)
    a = math.radians(200)
    c.segment(o, (r * math.cos(a), r * math.sin(a)), color="ink", width=style.CTRL)
    c.label((0.5 * r * math.cos(a), 0.5 * r * math.sin(a)), "r", pos="above")
    b = math.radians(-35)
    c.segment(o, (R * math.cos(b), R * math.sin(b)), color="ink", width=style.CTRL)
    c.label((0.86 * R * math.cos(b), 0.86 * R * math.sin(b)), "R", pos="below left")
    q = ((r + dr) * math.cos(math.radians(60)), (r + dr) * math.sin(math.radians(60)))
    c.arrow((q[0] + 0.5, q[1] + 0.5), q, color="accent", width=style.CTRL)
    c.label((q[0] + 0.5, q[1] + 0.5), r"\mathrm{d}r", pos="above right", color="accent")
    axis_dot(c, o)
