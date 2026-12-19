"""M1, Chapter 9, fig:dumbbell-tilted. A light rod with a mass at each end turns on an axle at the angle theta = 60
degrees to it (ex:tilted-dumbbell). L = 2 m r^2 [omega - n (n . omega)] is at right angles to the rod, in the plane of
the rod and the axle; its part L_perp across the axle turns with the body. With the upper mass to the right, as
drawn, dL/dt points into the page, so the left bearing pushes the axle up and the right bearing pushes it down."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("A horizontal axle turns in two bearings, drawn as small blocks at its two ends, with an arrow omega along the "
       "axle to the right. A rod through the centre of the axle carries a ball at each end; it makes the angle theta "
       "with the axle, the upper ball to the right. An arrow L from the centre points down and to the right, at right "
       "angles to the rod. A dashed line from its tip up to the axle shows its part across the axle, an arrow L perp "
       "pointing down. At the left bearing an arrow F pushes the axle up; at the right bearing an arrow minus F "
       "pushes it down.")

TH = 60.0


@figure("m1-09-dumbbell-tilted", size=(FULL, 2.5), alt=ALT)
def dumbbell(c):
    c.view(-2.9, 3.4, -1.35, 1.35)
    t = math.radians(TH)
    r = 1.15
    n = (math.cos(t), math.sin(t))
    xb = 1.75
    # the axle and its bearings
    c.segment((-2.2, 0), (2.2, 0), color="ink", width=2.4)
    for x in (-xb, xb):
        c.rounded_rect(x - 0.17, -0.17, x + 0.17, 0.17, 0.04, color="ink", width=style.VECTOR,
                       fill=tint("muted", 0.5))
    c.text((-xb - 0.2, 0.17), "bearing", pos="above left", color="mutedtext")
    c.text((xb + 0.2, -0.17), "bearing", pos="below right", color="mutedtext")
    c.arrow((2.2, 0), (3.0, 0), color="ink", width=style.VECTOR, label=r"\boldsymbol{\omega}", pos="above")
    # the rod and the masses
    p1, p2 = (r * n[0], r * n[1]), (-r * n[0], -r * n[1])
    c.segment(p2, p1, color="ink", width=style.CURVE)
    for p in (p1, p2):
        c.circle(p, 0.15, color="ink", width=style.VECTOR, fill=tint("accent", 0.5))
    c.label(p1, "m", pos="right", gap=8)
    c.label(p2, "m", pos="left", gap=8)
    c.angle((0, 0), (1, 0), p1, label=r"\theta", r=16)
    # L at right angles to the rod, and its part across the axle
    Ld = (math.sin(t), -math.cos(t))
    Lt = 1.15
    tip = (Lt * Ld[0], Lt * Ld[1])
    c.arrow((0, 0), tip, color="ink", width=style.CURVE, label=r"\mathbf{L}", pos="right")
    c.right_angle((0, 0), p1, tip)
    c.helper(tip, (tip[0], 0))
    c.arrow((0, 0), (0, tip[1]), color="accent", width=style.CURVE, label=r"\mathbf{L}_\perp", pos="left", at=0.8)
    # the forces of the bearings on the axle
    c.arrow((-xb, -1.1), (-xb, -0.2), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="left", at=0.3)
    c.arrow((xb, 1.1), (xb, 0.2), color="accent", width=style.CURVE, label=r"-\mathbf{F}", pos="right", at=0.3)
