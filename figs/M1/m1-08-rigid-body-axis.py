"""M1, Chapter 8, fig:rigid-body-axis. A flat rigid body turns about a fixed axis through O at right angles to the
page. A line OP drawn on the body makes the angle theta with a fixed reference line. Each point of the body moves on a
circle about the axis, and in a time dt every line of the body turns by the same angle. The faint copy is the body
a moment earlier."""

import math

from _m1_08 import axis_dot, turn_arrow

from phb.figlib import WIDE, figure, style, tint

ALT = ("A flat body of irregular shape pinned at a point O. A dashed horizontal line from O is the fixed reference "
       "line. A line from O to a point P of the body makes the angle theta with it. Two points of the body, P and Q, "
       "lie on dashed circles about O. A faint copy of the body, turned back a little, shows where it was a moment "
       "before, and a curved arrow shows the sense of the turn.")

SHAPE = [(-0.6, -0.5), (0.4, -0.75), (1.5, -0.35), (2.0, 0.35), (1.55, 1.05), (0.6, 1.25), (-0.35, 0.85),
         (-0.8, 0.2)]


def turned(pts, deg):
    a = math.radians(deg)
    return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]


@figure("m1-08-rigid-body-axis", size=(WIDE, 2.4), alt=ALT)
def body(c):
    th0, dth = 18.0, -14.0
    c.polygon(turned(SHAPE, th0 + dth), color="light", width=style.CONSTR, fill=tint("muted", 0.95))
    c.polygon(turned(SHAPE, th0), color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    o = (0.0, 0.0)
    c.segment(o, (2.9, 0.0), color="muted", width=style.CTRL, dash="dashed")
    c.text((2.9, 0.0), "reference line", pos="below left", color="mutedtext")
    p = turned([(1.7, 0.2)], th0)[0]
    q = turned([(0.3, 1.0)], th0)[0]
    for pt in (p, q):
        c.circle(o, math.hypot(*pt), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(o, p, color="ink", width=style.VECTOR)
    c.point(p, "P", pos="above")
    c.point(q, "Q", pos="above left")
    c.angle(o, (1.0, 0.0), p, label=r"\theta", r=22)
    axis_dot(c, o, label="O", pos="below left")
    turn_arrow(c, o, 2.35, 30, 70, label=r"\omega", pos="above right")
