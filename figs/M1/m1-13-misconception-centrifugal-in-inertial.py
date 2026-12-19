"""M1, Chapter 13, fig:misconception-centrifugal-in-inertial. A stone turns anticlockwise on a string, seen from above.
(a) The frame of the ground: the only force along the ground is the pull of the string, toward the centre. When the
string breaks, the stone moves on along the tangent (dots at equal times), not straight out. (b) The frame that
turns with the string: the stone is at rest, and the centrifugal force balances the pull of the string."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import add, ball, rot

ALT = ("Two views from above of a stone that turns anticlockwise on a string about a hand at the centre. Left, the "
       "frame of the ground: a dashed circle is the path of the stone; one arrow on the stone, the pull of the "
       "string, points to the centre. After the string breaks, a line of dots leaves the stone along the tangent, "
       "at right angles to the string; a grey dashed line straight out from the centre, crossed out, is not the "
       "path. Right, the frame that turns with the string: the stone is at rest, the pull of the string points in "
       "and the centrifugal force, of the same size, points out.")

R = 1.3
TH = math.radians(20)
L_F = 0.8


def common(c):
    c.circle((0, 0), R, color="muted", width=style.CTRL, dash="dashed", fill=None)
    c.point((0, 0), r=2.2)
    c.label((0, 0), "\\text{hand}", pos="below", gap=4)
    p = rot((R, 0), TH)
    c.segment((0, 0), p, color="ink", width=style.CTRL)
    return p


@figure("m1-13-misconception-centrifugal-in-inertial", size=(5.3, 2.5), panels=2, alt=ALT)
def stone(a, b):
    p = common(a)
    u = (math.cos(TH), math.sin(TH))
    t = (-math.sin(TH), math.cos(TH))
    a.arrow(p, add(p, u, -L_F), color="ink", width=1.2)
    a.label(p, "\\text{pull of the string}", pos="below right", gap=7)
    out = add(p, u, 1.0)
    a.segment(add(p, u, 0.15), out, color="muted", width=style.CTRL, dash="dashed")
    m = add(p, u, 0.45)
    for s in (1, -1):
        a.segment(add(add(m, u, 0.1 * s), t, 0.1), add(add(m, u, -0.1 * s), t, -0.1), color="muted",
                  width=style.VECTOR)
    a.label(out, "\\text{not straight out}", pos="above", color="mutedtext")
    v = 1.0 * 0.35
    a.arrow(p, add(p, t, 1.8), color="accent", width=style.CTRL, dash="dashed")
    for k in range(1, 6):
        a.point(add(p, t, v * k), color="accent", r=1.7)
    a.label(add(p, t, 1.8), "\\text{after the break}", pos="above", color="accent")
    a.arc((0, 0), 0.45, 100, 190, color="ink", width=style.CTRL, arrow="->")
    ball(a, p, 0.1)
    a.caption = "frame of the ground"
    p = common(b)
    b.arrow(p, add(p, u, -L_F), color="ink", width=1.2)
    b.label(p, "\\text{pull of the string}", pos="below right", gap=7)
    b.arrow(p, add(p, u, L_F), color="accent", width=1.2, label="\\text{centrifugal force}", pos="above")
    b.arc((0, 0), 0.45, 100, 190, color="ink", width=style.CTRL, arrow="->")
    b.label(rot((0.45, 0), math.radians(145)), "\\boldsymbol{\\Omega}", pos="above left")
    ball(b, p, 0.1)
    b.label(p, "\\text{at rest}", pos=150, gap=6)
    b.caption = "frame that turns with the string"
