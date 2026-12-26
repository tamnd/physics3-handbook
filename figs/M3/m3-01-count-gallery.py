"""M3, Chapter 1, fig:cns-count-gallery. Five systems with the number of coordinates that fix them: (a) a bead on a
straight wire, one, the distance s; (b) a pendulum in a plane, one, the angle; (c) a double pendulum in a plane, two
angles; (d) a dumbbell free in space, five; (e) a rigid body free in space, six, from three of its points."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Five small drawings in a row. (a) A straight sloping wire with a bead on it, and its distance s from the "
       "lower end; n equals 1. (b) A pendulum hanging from a ceiling at an angle theta from the vertical; n "
       "equals 1. (c) A double pendulum with the angles theta 1 and theta 2; n equals 2. (d) Two balls joined by "
       "a rod, with three small axes x, y and z beside them; n equals 5. (e) A lumpy body with three of its "
       "points A, B and C joined by dashed lines; n equals 6.")


def pend(c, p, th, length):
    q = np.array([p[0] + length * math.sin(th), p[1] - length * math.cos(th)])
    c.segment(p, q, color="ink", width=ph.PART)
    return q


@figure("m3-01-count-gallery", size=(FULL, 2.0), panels=5, alt=ALT)
def gallery(a, b, c, d, e):
    for cv in (a, b, c, d, e):
        cv.view(0.0, 1.0, 0.0, 1.25)
    # (a) the bead on a straight wire
    p0, p1 = np.array([0.08, 0.2]), np.array([0.92, 0.85])
    a.segment(p0, p1, color="ink", width=style.CURVE)
    q = p0 + 0.6 * (p1 - p0)
    ph.dimension(a, p0, q, "s", offset=-0.1)
    k.bead(a, q, 0.05)
    a.caption = "$n = 1$"
    # (b) a pendulum
    top = np.array([0.4, 1.12])
    ph.ceiling(b, 0.15, 0.65, 1.12)
    bob = pend(b, top, math.radians(25), 0.8)
    b.segment(top, top - (0, 0.55), color="muted", width=style.CTRL, dash="dashed")
    b.angle(top, top - (0, 1), bob, r"\theta", r=16)
    k.bead(b, bob, 0.07)
    b.caption = "$n = 1$"
    # (c) a double pendulum
    top = np.array([0.35, 1.12])
    ph.ceiling(c, 0.1, 0.6, 1.12)
    b1 = pend(c, top, math.radians(20), 0.55)
    b2 = pend(c, b1, math.radians(45), 0.4)
    for p in (top, b1):
        c.segment(p, p - (0, 0.3), color="muted", width=style.CTRL, dash="dashed")
    c.angle(top, top - (0, 1), b1, r"\theta_1", r=11)
    c.angle(b1, b1 - (0, 1), b2, r"\theta_2", r=12)
    k.bead(c, b1, 0.06)
    k.bead(c, b2, 0.06)
    c.caption = "$n = 2$"
    # (d) a dumbbell in space, with small axes
    p, q = np.array([0.2, 0.45]), np.array([0.75, 0.9])
    d.segment(p, q, color="ink", width=ph.PART)
    k.bead(d, p, 0.09)
    k.bead(d, q, 0.09)
    o = np.array([0.62, 0.15])
    for v, name in (((0.25, 0.0), "x"), ((0.14, 0.12), "y"), ((0.0, 0.25), "z")):
        d.arrow(o, o + np.array(v), color="muted", width=style.AXIS)
        d.label(o + np.array(v), name, pos="auto", color="muted", gap=1.2)
    d.caption = "$n = 5$"
    # (e) a rigid body and three of its points
    t = np.linspace(0, 2 * math.pi, 120)
    rr = 0.44 + 0.06 * np.cos(3 * t) + 0.035 * np.sin(2 * t)
    blob = np.stack([0.5 + rr * np.cos(t), 0.62 + 0.9 * rr * np.sin(t)], axis=1)
    e.path(blob, color="ink", width=ph.PART, closed=True, fill=tint("muted", 0.86))
    A, B, C = np.array([0.4, 0.57]), np.array([0.6, 0.57]), np.array([0.5, 0.73])
    e.polygon([A, B, C], color="ink", width=style.CTRL, dash="dashed")
    for P, name, pos in ((A, "A", "below"), (B, "B", "below"), (C, "C", "above")):
        e.point(P, name, pos=pos)
    e.caption = "$n = 6$"
