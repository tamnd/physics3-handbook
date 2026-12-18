"""M1, Chapter 8, fig:tangential-radial-accel. A point P on a wheel that turns counterclockwise and speeds up. Its
acceleration has a part a_par = alpha r along the velocity (tangential) and a part a_perp = omega^2 r toward the axis
(radial). The arrows are drawn for alpha r = 0.6 and omega^2 r = 1.0 in arbitrary units, so the total points inward and
forward."""

import math

from _m1_08 import axis_dot, turn_arrow

from phb.figlib import WIDE, figure, style, tint

ALT = ("A wheel seen face on, turning counterclockwise and speeding up. At a point P on the rim, the velocity arrow "
       "points along the rim. The acceleration has two parts: a short arrow along the velocity, alpha r, and a longer "
       "arrow toward the centre, omega squared r. Their sum, the total acceleration a, points inward and forward.")


@figure("m1-08-tangential-radial-accel", size=(WIDE, 2.3), alt=ALT)
def acc(c):
    o = (0.0, 0.0)
    R = 1.6
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    th = math.radians(35)
    p = (R * math.cos(th), R * math.sin(th))
    t = (-math.sin(th), math.cos(th))
    n = (-math.cos(th), -math.sin(th))
    c.segment(o, p, color="muted", width=style.CTRL)
    c.label((0.25 * p[0], 0.25 * p[1]), "r", pos=-55)
    at, an = 0.6, 1.0
    pv = (p[0] - 0.16 * n[0], p[1] - 0.16 * n[1])
    c.arrow(pv, (pv[0] + 1.0 * t[0], pv[1] + 1.0 * t[1]), color="ink", label=r"\mathbf{v}", pos="above")
    c.arrow(p, (p[0] + at * t[0], p[1] + at * t[1]), color="accent", width=style.CURVE)
    c.label((p[0] + at * t[0], p[1] + at * t[1]), r"a_\parallel = \alpha r", pos=150, color="accent")
    q = (p[0] + an * n[0], p[1] + an * n[1])
    c.arrow(p, q, color="accent", width=style.CURVE)
    c.label((p[0] + 0.5 * an * n[0], p[1] + 0.5 * an * n[1]), r"a_\perp = \omega^2 r", pos=-55, color="accent")
    s = (p[0] + at * t[0] + an * n[0], p[1] + at * t[1] + an * n[1])
    c.helper((p[0] + at * t[0], p[1] + at * t[1]), s)
    c.helper(q, s)
    c.arrow(p, s, color="ink", width=style.CURVE, label=r"\mathbf{a}", pos="left")
    c.point(p, "P", pos="right")
    axis_dot(c, o)
    turn_arrow(c, o, R + 0.3, 190, 240, label=r"\omega,\ \alpha", pos="below left")
