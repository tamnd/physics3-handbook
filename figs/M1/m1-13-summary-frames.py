"""M1, Chapter 13, fig:summary-frames. The three kinds of accelerated frames. (a) A frame that accelerates in a line
with A: the inertial force -mA, and a pendulum that hangs along g - A (A = 3.0 m/s^2, the bus of Section 13.1, tilt
17.0 degrees). (b) A frame that falls freely toward a body below it: only the tidal acceleration is left, outward
along the line to the body and inward across it. (c) A frame that turns anticlockwise with Omega: the centrifugal
force away from the axis on a body at rest in it, and the Coriolis force to the right of the velocity v' of a body
that moves in it."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import BUS_A, BUS_THETA, G, box, rot, tidal_acc

ALT = ("Three small drawings. Left: a box that accelerates to the right, with a pendulum that hangs from its roof "
       "and leans back, to the left; on the bob an arrow m g points down and an arrow minus m A points back. "
       "Middle: a round frame that falls toward a body below it, with small arrows round its edge that point "
       "outward along the line to the body and inward across it. Right: a disc that turns anticlockwise; a body at "
       "rest on it has an arrow away from the centre, the centrifugal force, and a body that moves to the left has "
       "a Coriolis arrow at right angles to its velocity, to its right.")


@figure("m1-13-summary-frames", size=(FULL, 2.0), panels=3, share=False, ratios=(1, 0.8, 1.35), alt=ALT)
def frames(a, b, c):
    # (a) the frame that accelerates in a line
    box(a, -1.2, -1.2, 1.2, 1.2, color="ink", fill=tint("muted", 0.92))
    a.arrow((-0.6, -1.55), (0.6, -1.55), color="accent", width=style.CURVE)
    a.label((0.6, -1.55), "\\mathbf{A}", pos="right", color="accent")
    th = math.radians(BUS_THETA)
    assert abs(math.degrees(math.atan(BUS_A / G)) - 17.0) < 0.05
    top, ln = (0.3, 1.2), 1.5
    bob = (top[0] - ln * math.sin(th), top[1] - ln * math.cos(th))
    a.segment(top, bob, color="ink", width=style.VECTOR)
    a.segment(top, (top[0], top[1] - ln), color="muted", width=style.CTRL, dash="dotted")
    a.circle(bob, 0.12, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    k = 0.6
    a.arrow(bob, (bob[0], bob[1] - k), color="ink", width=style.VECTOR)
    a.label((bob[0], bob[1] - k), "m\\mathbf{g}", pos="right")
    a.arrow(bob, (bob[0] - k * BUS_A / G * 2.2, bob[1]), color="accent", width=style.VECTOR)
    a.label((bob[0] - k * BUS_A / G * 2.2, bob[1]), "-m\\mathbf{A}", pos="above left", color="accent")
    a.caption = "accelerates in a line"
    # (b) the frame that falls freely toward a body below
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.92))
    for i in range(12):
        ang = 2 * math.pi * i / 12
        p = (math.cos(ang), math.sin(ang))
        t = tidal_acc(p, d=(0.0, -1.0), k=0.25)
        b.arrow(p, (p[0] + t[0], p[1] + t[1]), color="accent", width=style.VECTOR)
    b.point((0, 0), r=1.8)
    b.circle((0, -2.3), 0.35, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    b.label((0.35, -2.3), "M", pos="right", gap=3)
    b.caption = "falls freely"
    # (c) the frame that turns
    c.circle((0, 0), 1.5, color="ink", width=style.VECTOR, fill=tint("muted", 0.92))
    c.point((0, 0), r=1.6)
    c.arc((0, 0), 1.75, 25, 75, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((1.75, 0.0), math.radians(50)), "\\boldsymbol{\\Omega}", pos="above right")
    p = rot((0.5, 0.0), math.radians(135))
    c.point(p, color="ink", r=2.2)
    tip = rot((1.2, 0.0), math.radians(135))
    c.arrow(p, tip, color="accent", width=style.VECTOR)
    c.text(tip, "centrifugal", pos="above right", color="accent")
    q = (0.3, -0.85)
    c.point(q, color="ink", r=2.2)
    c.arrow(q, (q[0] - 0.75, q[1]), color="ink", width=style.VECTOR)
    c.label((q[0] - 0.75, q[1]), "\\mathbf{v}'", pos="left")
    # the Coriolis force -2 Omega x v' is to the right of v': for v' along -x and Omega up, along +y
    c.arrow(q, (q[0], q[1] + 0.65), color="accent", width=style.VECTOR)
    c.text((q[0], q[1] + 0.65), "Coriolis", pos="right", color="accent")
    c.caption = "turns"
